; === Mandelbrot Set for Tiny Lisp ===

; utilities
(define square (lambda (x) (* x x)))
(define map (lambda (f xs) (if (null? xs) (quote ()) (cons (f (car xs)) (map f (cdr xs))))))

; z = z^2 + c, iterate until escape or max
(define mandel-iter (lambda (zr zi cr ci i max) (if (> i max) max (if (> (+ (* zr zr) (* zi zi)) 4.0) i (mandel-iter (+ (- (* zr zr) (* zi zi)) cr) (+ (* 2.0 (* zr zi)) ci) cr ci (+ i 1) max)))))

; map iteration count to ascii
(define pick-char (lambda (n max) (if (= n max) (display (quote *)) (if (< n 5) (display (quote .)) (if (< n 10) (display (quote o)) (if (< n 15) (display (quote +)) (if (< n 20) (display (quote #)) (display (quote @)))))))))

; draw one row
(define mandel-row (lambda (x y xmax xstep) (if (> x xmax) (newline) (begin (pick-char (mandel-iter 0.0 0.0 x y 0 25) 25) (mandel-row (+ x xstep) y xmax xstep)))))

; draw all rows
(define mandel (lambda (ymin ymax xmin xmax rows cols) (begin (define ystep (/ (- ymax ymin) rows)) (define xstep (/ (- xmax xmin) cols)) (define draw-rows (lambda (y) (if (> y ymax) 0 (begin (mandel-row xmin y xmax xstep) (draw-rows (+ y ystep)))))) (draw-rows ymin))))

; go!
(mandel -1.2 1.2 -2.2 0.8 30 72)
