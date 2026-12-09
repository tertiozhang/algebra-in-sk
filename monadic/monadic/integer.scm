(load "natural.scm")


;获取一个整数的符号位
(define  sign_bit
  (lambda (x)
    (if (null? (cdr x))
	(car x)
	(sign_bit (cdr x)))))
;判断一个整数符号位是否为正
(define positive_num?
  (lambda (x)
    (if (eq? (sign_bit x) #t)
	#t
	#f)))
;整数符号位取反
(define negation
  (lambda (x)
    (if (null? (cdr x))
	(if (eq? (car x) #t)
	    (cons #f (quote ()))
	    (cons #t (quote ())))
	(negation (cdr x)))))
;自然数转整数 symbol符号位
(define natural_to_int
  (lambda (x symbol)
    (if (null? x)
	(cons symbol (quote ()))
	(cons (car x) (natural_to_int (cdr x) symbol)))))
;整数转自然数，去掉符号位
(define int_to_natural
  (lambda (x)
    (if (null? (cdr x))
	(quote ())
	(cons (car x) (int_to_natural (cdr x))))))
(define isInteger
  (lambda (x)
    (if (isNaturalNumber x)
	(> (length x) 1)
	#f)))
(define isZero
  (lambda (x)
    (zero? (int_to_natural x))))
;(isZero (list #f #t #t))
