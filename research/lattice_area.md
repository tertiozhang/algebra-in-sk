# Can counting dots recover an area?

Consider a connected, bounded planar region with a simple polygonal outer boundary and $h$ disjoint simple holes strictly inside. All vertices have integer coordinates. The holes exclude their interiors and retain their boundaries. The rings do not touch or intersect. Write $D=2A$ for twice the area, $b$ for the number of distinct boundary lattice points, $i$ for the number strictly inside the region, and $\chi=1-h$. Then

$$D=2i+b-2\chi.$$

This is Pick's theorem with the Euler characteristic of the region. [Pick's original paper, 1899](https://www.zobodat.at/pdf/Lotos_47_0311-0319.pdf)

## Why an empty lattice triangle has area one half

Translate a vertex to zero. A triangle containing only its three lattice vertices has primitive edges, since the open segment between endpoints of displacement $(u,v)$ contains $\gcd(|u|,|v|)-1$ lattice points. Bézout's identity provides an integer change of coordinates with determinant one taking a primitive edge to $(1,0)$. For instance choose $a,b$ with $au+bv=1$ and use matrix rows $(a,b),(-v,u)$. It preserves the lattice and area. Reflect if needed and shear parallel to the base. The third vertex is now $(c,d)$ with $d>0$ and $0\le c<d$.

For $d>1$, the horizontal slice at height 1 runs from $c/d$ to $1+(c-1)/d$. If $c=0$ it contains the lattice point $(0,1)$, and if $c\ge1$ it contains $(1,1)$. Neither is a vertex, contradicting emptiness. Thus $d=1$ and the area is $1/2$. Conversely a triangle with determinant of magnitude one is an integer change of coordinates of the unit half-square and is empty.

## Why a hole changes the count

Start with a triangulation using boundary vertices, introducing diagonals through the region when needed. This uses the standard triangulation theorem for simple polygonal regions with disjoint holes. Split triangles along any extra lattice point on an edge or in the interior. Split both incident triangles on a shared edge. Each new triangle has positive integral double area. Their total double area stays fixed, so the number of triangles cannot grow indefinitely. In the final triangulation all triangles are empty and all lattice points are vertices.

Let $T,E,V$ count triangles, edges and vertices. Then $T=D$, $V=i+b$, and each of the $b$ unit lattice boundary segments is incident to one triangle. Every other edge is incident to two. Hence $3T=2E-b$. The planar graph has the $T$ triangle faces, $h$ hole faces and one exterior face. Euler's formula gives $V-E+T=1-h$. Eliminating $E$ gives the stated identity. A unit lattice segment here means one primitive lattice step, which may have Euclidean length greater than one.

A $1\times7$ rectangle and a $3\times3$ square with its open central unit square removed both have $i=0,\ b=16$. Their areas are 7 and 8. The extra hole accounts for exactly one square unit when these two counts agree.

## Recovering area by observing dilations

At a positive integer scale $n$, every edge gcd scales by $n$, area scales by $n^2$, and $\chi$ stays fixed. Let $L(n)$ include all boundary and interior lattice points and let $I(n)$ count just the interior. Applying Pick gives

$$L(n)=\frac{Dn^2+bn}{2}+\chi,\qquad I(n)=\frac{Dn^2-bn}{2}+\chi.$$

Thus evaluating the *counting polynomial* at $-n$ gives the interior count at $n$. These formulas assume positive physical scale. The polynomial's constant term records topology. For a convex lattice polygon, $L$ is its Ehrhart polynomial and the identity $L(-n)=I(n)$ is Ehrhart–Macdonald reciprocity in dimension two. The calculation above also proves the identity for the regions with holes considered here. [Beck and Ehrenborg on Ehrhart–Macdonald reciprocity](https://arxiv.org/abs/math/0504230)

The three-point second difference
$$L(n+2)-2L(n+1)+L(n)=D$$
recovers twice the area without knowing the number of holes. If $\chi$ is known, two readings at scales 1 and 2 suffice via $D=L(2)-2L(1)+\chi$.

For a concrete ambiguity take the square frame above and a pentagon with vertices $(0,0),(4,0),(4,2),(1,2),(0,3)$. The pentagon is a $4\times2$ rectangle plus a unit half-square. It has $D=17,b=13,\chi=1$. The frame has $D=16,b=16,\chi=0$. Both give 16 and 48 at scales 1 and 2. At scale 3 they give 97 and 96 respectively. This shows the first **two** positive readings do not universally suffice when topology is unknown. The example makes no lower-bound claim about arbitrary choices of scales.

## Where the planar argument breaks

For each positive integer $h$, take the Reeve tetrahedron with vertices $(0,0,0),(1,0,0),(0,1,0),(1,1,h)$. Its determinant has magnitude $h$, so its volume is $h/6$. The only lattice points in the closed tetrahedron are its four vertices. At an intermediate integer height $z$, set $t=z/h$. A point in that slice must satisfy $x,y\ge t$ and $x+y\le1+t$. Since $0<t<1$, integer $x,y$ would both be at least 1 but their sum strictly less than 2. The base and apex give all four points. Empty lattice simplices in three dimensions can therefore have arbitrarily different volumes. [Reeve, *On the Volume of Lattice Polyhedra*, 1957](https://doi.org/10.1112/plms/s3-7.1.378)

In this family a second scale reveals the missing parameter. At scale 2 the sum bound becomes $x+y\le2+t$ with $0\le t\le2$. The base has six points. Each of the $h-1$ integer layers with $0<t<1$ contains just $(1,1)$ in its horizontal coordinates. The layer $t=1$ has three points, those with $1<t<2$ have none, and the apex has one. The total is $h+9$.

## The SK measurements

A closed edge walk accepts a binary edge operation with an accumulator and a starting value. The same walk folds the gcd of the coordinate differences along the edges, or the two coordinate products in the shoelace formula. Each boundary vertex is counted once by counting the start and omitting the end of every primitive step. The difference of the two product sums gives oriented double area by cancellation along internal triangle edges. Trace holes with orientation opposite to the outer ring and take the absolute value after combining all rings. Reversing every orientation leaves the two measurements unchanged.

The SK coordinate representation uses Church naturals. A common integer translation moves any finite signed input into that representation and preserves the measurements. Inputs are promised valid polygonal boundaries. The number of holes is supplied for applying the counting formula. The experiment checks the measurements directly from each SK walk, then supplies their numeral values to the dilation terms. It also checks a complete walk-to-count composition without reading intermediate values. A separate enumerator classifies every lattice point in the bounding box by exact point-on-segment and integer ray-crossing tests. It supplies the independent reference counts. The general planar and tetrahedral statements are proved above. [Experiment](lattice_area.py) · [Worked SK expressions](../book/en/natural-numbers.md#can-counting-dots-recover-an-area) · [Interactive polygons](https://tertiozhang.github.io/algebra-in-sk/#numbers/lattice-area)
