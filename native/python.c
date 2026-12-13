/* CPython adapter. No Python callbacks or borrowed references in the C reducers. */
#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include "dispatch.h"
#include <string.h>

typedef struct { PyObject *obj; sk_id left; } frame;

static int pack(PyObject *obj, sk_pool *p, PyObject *atoms, PyObject *seen, sk_id *root, sk_id slot) {
    frame *path = NULL;
    size_t n = 0, capacity = 0;
    int ok = 0;
    for (;;) {
        sk_id id;
        if (PyUnicode_Check(obj)) {
            if (PyUnicode_CompareWithASCIIString(obj,"s") == 0) id = SK_S;
            else if (PyUnicode_CompareWithASCIIString(obj,"k") == 0) id = SK_K;
            else if (slot!=SK_NONE && PyUnicode_CompareWithASCIIString(obj,"M")==0) id=slot;
            else {
                if (PyList_GET_SIZE(atoms) >= 16777216) { PyErr_NoMemory(); break; }
                id = SK_VAR + (sk_id)PyList_GET_SIZE(atoms);
                if (PyList_Append(atoms,obj) < 0) break;
            }
        } else if (PyTuple_Check(obj) && PyTuple_GET_SIZE(obj) == 2) {
            /* Identity hashing keeps genuinely shared subtrees shared and
               avoids hashing an arbitrarily deep nested tuple. */
            PyObject *key = PyLong_FromVoidPtr(obj);
            if (!key) break;
            PyObject *cached = PyDict_GetItemWithError(seen,key);
            Py_DECREF(key);
            if (!cached) {
                if (PyErr_Occurred()) break;
                if (n == capacity) {
                    if (capacity >= 16777216) { PyErr_NoMemory(); break; }
                    capacity = capacity ? 2*capacity : 64;
                    frame *next = PyMem_Realloc(path,capacity*sizeof(*path));
                    if (!next) { PyErr_NoMemory(); break; }
                    path = next;
                }
                path[n++] = (frame){obj,SK_NONE};
                obj = PyTuple_GET_ITEM(obj,0);
                continue;
            }
            id = (sk_id)PyLong_AsUnsignedLong(cached);
        } else {
            PyErr_SetString(PyExc_TypeError,"expected SK atoms (strings) and pairs");
            break;
        }
        for (;;) {
            if (!n) { *root = id; ok = 1; goto finish; }
            frame *f = &path[n-1];
            if (f->left == SK_NONE) {
                f->left = id;
                obj = PyTuple_GET_ITEM(f->obj,1);
                break;
            }
            id = sk_app(p,f->left,id);
            if (id == SK_NONE) { PyErr_NoMemory(); goto finish; }
            PyObject *key = PyLong_FromVoidPtr(f->obj);
            PyObject *val = PyLong_FromUnsignedLong(id);
            int failed = !key || !val || PyDict_SetItem(seen,key,val) < 0;
            Py_XDECREF(key);
            Py_XDECREF(val);
            if (failed) goto finish;
            n--;
        }
    }
finish:
    PyMem_Free(path);
    return ok;
}

static PyObject *unpack(const sk_pool *p, sk_id id, PyObject *atoms) {
    /* Only visit the final tree. Intermediate S applications stay in C. */
    frame *path = NULL;
    size_t n = 0, capacity = 0;
    PyObject *out = NULL;
    for (;;) {
        while (sk_app_id(id)) {
            if (n == capacity) {
                capacity = capacity ? 2*capacity : 64;
                frame *next = PyMem_Realloc(path,capacity*sizeof(*path));
                if (!next) { PyErr_NoMemory(); goto done; }
                path = next;
            }
            path[n++] = (frame){NULL,p->nodes[id].right};
            id = p->nodes[id].left;
        }
        out = id >= SK_VAR ? Py_NewRef(PyList_GET_ITEM(atoms,id-SK_VAR))
                           : PyUnicode_FromString(id == SK_S ? "s" : "k");
        if (!out) goto done;
        while (n && path[n-1].obj) {
            PyObject *left = path[--n].obj;
            PyObject *pair = PyTuple_Pack(2,left,out);
            Py_DECREF(left);
            Py_DECREF(out);
            out = pair;
            if (!out) goto done;
        }
        if (!n) break;
        path[n-1].obj = out;
        id = path[n-1].left;
        out = NULL;
    }
done:
    while (n) { --n; Py_XDECREF(path[n].obj); }
    PyMem_Free(path);
    return out;
}

static PyObject *reduce(PyObject *self, PyObject *args) {
    (void)self;
    PyObject *term;
    long long budget;
    int checked = 1, allow_unknown = 0;
    if (!PyArg_ParseTuple(args,"OL|pp:reduce",&term,&budget,&checked,&allow_unknown)) return NULL;
    if (budget < 0) return PyErr_Format(PyExc_ValueError,"negative SK budget");
    sk_pool p;
    if (!sk_init(&p)) return PyErr_NoMemory();
    PyObject *atoms = PyList_New(0), *out = NULL;
    sk_id root;
    PyObject *seen = PyDict_New();
    int packed = atoms && seen && pack(term,&p,atoms,seen,&root,SK_NONE);
    Py_XDECREF(seen);
    if (packed) {
        sk_result r;
        Py_BEGIN_ALLOW_THREADS
        r = checked ? sk_checked(&p,root,(uint64_t)budget)
                    : sk_stack(&p,root,(uint64_t)budget);
        Py_END_ALLOW_THREADS
        if (r.status == SK_OK) {
            PyObject *nf = unpack(&p,r.root,atoms);
            if (nf) out = Py_BuildValue("(NK)",nf,(unsigned long long)r.steps);
        } else if (r.status == SK_TIMEOUT) {
            if (allow_unknown) out = Py_NewRef(Py_None);
            else PyErr_SetString(PyExc_RuntimeError,"Unknown: partition budget exhausted");
        } else if (r.status == SK_MISMATCH) {
            PyErr_SetString(PyExc_AssertionError,"C reducers disagree");
        } else PyErr_SetString(PyExc_MemoryError,"Unknown: SK workspace exhausted");
    }
    Py_XDECREF(atoms);
    sk_destroy(&p);
    return out;
}

static PyObject *table_row(const uint32_t *values, Py_ssize_t n) {
    PyObject *result=PyList_New(n);
    if (!result) return NULL;
    for (Py_ssize_t i=0;i<n;i++) {
        uint32_t value=values[i], mask=value&255;
        char label[5]={0};
        if (mask<16) {
            for (unsigned j=0;j<4;j++) label[j]=(char)('0'+((mask>>(3-j))&1));
        } else if (mask==SK_STUCK || mask==SK_UNKNOWN) label[0]=mask==SK_STUCK ? '-' : '?';
        else {
            Py_DECREF(result);
            return PyErr_Format(PyExc_AssertionError,"invalid SK observation");
        }
        PyObject *pair=Py_BuildValue("(sI)",label,value>>8);
        if (!pair) { Py_DECREF(result); return NULL; }
        PyList_SET_ITEM(result,i,pair);
    }
    return result;
}

/* A batch shares its pool and identity dictionary. Keep both input sequences
   alive during packing. Each invocation owns its session, including Metal. */
static PyObject *tables(PyObject *self, PyObject *args) {
    (void)self;
    PyObject *src, *device, *choices=Py_None;
    int workers, report=0, cap=64;
    if (!PyArg_ParseTuple(args,"OiO|Opi:tables",&src,&workers,&device,&choices,&report,&cap)) return NULL;
    if (cap<64 || (unsigned)cap>SK_MAX_PROBE_STEPS)
        return PyErr_Format(PyExc_ValueError,"expected 64 <= max_budget <= %u",SK_MAX_PROBE_STEPS);
    if (workers<0 || workers>64) return PyErr_Format(PyExc_ValueError,"invalid worker count");
    if (device!=Py_None && !PyBool_Check(device))
        return PyErr_Format(PyExc_TypeError,"expected None or a Boolean device flag");
    sk_backend mode=device==Py_None ? SK_AUTO : device==Py_True ? SK_METAL : SK_CPU;
    sk_pool p={0};
    sk_session session={0};
    sk_run run;
    sk_id *ids=NULL, variants[256]={0}, slot=SK_NONE;
    PyObject *result=NULL, *defs=NULL, *atoms=NULL, *seen=NULL;
    PyObject *items=PySequence_Tuple(src);
    if (!items) return NULL;
    Py_ssize_t n=PyTuple_GET_SIZE(items), rows=1;
    if (choices!=Py_None) {
        defs=PySequence_Tuple(choices);
        if (!defs) goto end;
        rows=PyTuple_GET_SIZE(defs);
    }
    if (rows<1 || rows>256 || n>16777216/rows) {
        PyErr_SetString(PyExc_ValueError,"expected 1..256 rows and at most 2^24 observations");
        goto end;
    }
    atoms=PyList_New(0);
    seen=PyDict_New();
    ids=PyMem_Malloc(((size_t)n*(rows+1)+1)*sizeof(*ids));
    if (!ids || !seen || !atoms || !sk_init(&p)) { PyErr_NoMemory(); goto end; }
    if (defs) {
        for (Py_ssize_t j=0;j<rows;j++) {
            if (!pack(PyTuple_GET_ITEM(defs,j),&p,atoms,seen,&variants[j],SK_NONE)) goto end;
            if (PyList_GET_SIZE(atoms)) {
                PyErr_SetString(PyExc_ValueError,"definitions must be closed s/k terms");
                goto end;
            }
        }
        slot=sk_app(&p,SK_S,SK_K);
        if (slot==SK_NONE) { PyErr_NoMemory(); goto end; }
    }
    for (Py_ssize_t i=0; i<n; i++) {
        if (!pack(PyTuple_GET_ITEM(items,i),&p,atoms,seen,&ids[i],slot)) goto end;
        if (PyList_GET_SIZE(atoms)) {
            PyErr_SetString(PyExc_ValueError,defs ? "templates require s/k and M" :
                                                   "tables requires closed s/k terms");
            goto end;
        }
    }
    Py_CLEAR(seen);
    sk_batch b={&p,sk_app(&p,SK_S,SK_K),ids,(uint32_t)n,ids+n,SK_TERMINAL_FIRST};
    if (b.false_term==SK_NONE) { PyErr_NoMemory(); goto end; }
    int ok, extended=1;
    sk_retry_stats extra={0};
    Py_BEGIN_ALLOW_THREADS
    ok=sk_dispatch(&session,&b,slot,variants,(unsigned)rows,mode,(unsigned)workers,&run);
    if (ok && cap>64 && n) {
        if (run.values!=b.out) memcpy(b.out,run.values,(size_t)rows*n*sizeof(*b.out));
        extended=sk_retry_unknown(&b,slot,variants,(unsigned)rows,(unsigned)cap,&extra);
        run.values=b.out;
    }
    Py_END_ALLOW_THREADS
    if (!extended) { PyErr_NoMemory(); goto end; }
    if (!ok) {
        PyErr_SetString(PyExc_RuntimeError,mode==SK_METAL ?
                        "Metal batch unavailable or failed" : "CPU batch failed");
        goto end;
    }
    if (!defs) result=table_row(run.values,n);
    else {
        result=PyList_New(rows);
        if (!result) goto end;
        for (Py_ssize_t j=0;j<rows;j++) {
            PyObject *row=table_row(run.values+j*n,n);
            if (!row) { Py_CLEAR(result); goto end; }
            PyList_SET_ITEM(result,j,row);
        }
    }
    if (report && result) {
        PyObject *info=Py_BuildValue("{s:s,s:s,s:I,s:I,s:I,s:K,s:I,s:n,s:n,s:I,s:I,s:K}",
            "backend",run.backend==SK_METAL ? "metal" : "cpu","reason",run.reason,
            "workers",run.workers,"samples",run.samples,"sample_overflows",run.overflows,
            "estimated_steps",(unsigned long long)run.estimated_steps,"retries",run.retries,
            "rows",rows,"columns",n,
            "budget_replays",extra.replayed,"budget_decided",extra.decided,
            "prior_steps",(unsigned long long)extra.prior_steps);
        if (!info) { Py_CLEAR(result); goto end; }
        result=Py_BuildValue("(NN)",result,info);
    }
end:
    sk_close(&session);
    sk_destroy(&p);
    PyMem_Free(ids);
    Py_XDECREF(atoms);
    Py_XDECREF(seen);
    Py_XDECREF(defs);
    Py_DECREF(items);
    return result;
}

static PyMethodDef methods[] = {
    {"tables",tables,METH_VARARGS,"Boolean tables and contraction counts for closed SK terms."},
    {"reduce",reduce,METH_VARARGS,"Full normal form and S/K contractions."},
    {NULL,NULL,0,NULL}
};

static struct PyModuleDef module = {
    PyModuleDef_HEAD_INIT, "_sknative", NULL, -1, methods, NULL, NULL, NULL, NULL
};

PyMODINIT_FUNC PyInit__sknative(void) { return PyModule_Create(&module); }
