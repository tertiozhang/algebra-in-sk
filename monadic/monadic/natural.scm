(define atom?
  (lambda (x)
    (if (pair? x)
	#f
	(if (null? x)
	    #f
	    #t))))
(define xor
  (lambda (a b)
    (if a
	(not b)
	b)))
;两个自然数相减，大减小
(define full_sub
  (lambda (l1 l2 borrow)
    (if (null? l2)
	(if (null? l1)
	    (quote ())
	    (if borrow
		(cons (not (car l1))
		      (full_sub  (cdr l1)
				 (quote ())
				 (not (car l1))))
		l1))
	(if borrow
	    (cons (not (xor (car l1) (car l2)))
		  (full_sub  (cdr l1)
			     (cdr l2)
			     (if (and (car l1) (not (car l2)))
				 #f
				 #t)))
	    (cons (xor (car l1) (car l2))
		  (full_sub  (cdr l1)
			     (cdr l2)
			     (if (and (not (car l1)) (car l2))
				 #t
				 #f)))))))

;两个自然数相加
(define full_adder
  (lambda (l1 l2 carry)
    (if (null? l1)
	(if (null? l2)
	    (if carry
		(cons #t (quote ()))
		(quote ()))
	    (if carry
		(cons (not (car l2))
		      (full_adder (quote ()) (cdr l2) (car l2)))
		l2))
	(if (null? l2)
	    (if carry
		(cons (not (car l1))
		      (full_adder (cdr l1) (quote ()) (car l1)))
		l1)
	    (if carry
		(cons (not (xor (car l1) (car l2)))
		      (full_adder (cdr l1) (cdr l2) (or (car l1) (car l2))))
		(cons (xor (car l1) (car l2))
		      (full_adder (cdr l1) (cdr l2) (and (car l1) (car l2)))))))))
 
;把一个自然数反转
(define reversal
  (lambda (x)
    (reversal1 x (quote()))))
(define reversal1
  (lambda (l tem)
    (if (null? l)
	tem
	(reversal1 (cdr l) (cons (car l) tem)))))
(define greater_than
  (lambda (l1 l2)
    (if (> (length l1) (length l2))
	#t
	(if (> (length l2) (length l1))
	    #f
	    (if (and (car l1) (not (car l2)))
		#t
		(if (and (not (car l1)) (car l2))
		    #f
		    (greter_than (cdr l1) (cdr l2))))))))
 
;比较两个自然数大小
(define greater
 (lambda (l1 l2)
  (greater_than (remove_pre_zero (reversal l1)) (remove_pre_zero (reversal l2)))))
(define naturalNum?
  (lambda (x)
    (if (null? x)
	#t
	(if (atom? (car x))
	    (if (number? (car x))
		#f
		(if (or (eq? (car x) #t) (eq? (car x) #f))
		    (naturalNum? (cdr x))
		    #f))
	    #f))))
;是否是自然数
(define isNaturalNumber
  (lambda (x)
    (if (atom? x)
	#f
	(if (null? x)
	    #f
	    (naturalNum? x)))))
(define remove_pre_zero
  (lambda (x)
    (if (null? (cdr x))
	x
	(if (car x)
	    x
	    (remove_pre_zero (cdr x))))))

(define zero?
  (lambda (x)
    (if (null? x)
	#t
	(if (car x)
	    #f
	    (zero? (cdr x))))))

;(greater (list #f #t) (list #t #t #t #t #f #f #f #f))
