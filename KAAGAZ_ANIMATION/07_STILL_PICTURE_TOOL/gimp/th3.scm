(define (full i f nm sat c) (let ((l (img i f nm 0 0 1.0))) (fit l) (sharp i l 0.45) (hue l 0 0 sat) (bc l 0.03 c) l))
(define (thinrim i l nm col dx dy op) (let ((g (edge i l nm col dx dy 5 op))) g))
; sweat drop
(define (drop i nm x y s) (let ((l (lay i nm 100 N))) (gimp-image-select-ellipse i 2 (- x (* 8 s)) (- y (* 8 s)) (* 16 s) (* 18 s)) (let ((p (list (- x (* 7 s)) y x (- y (* 24 s)) (+ x (* 7 s)) y))) (gimp-image-select-polygon i 0 6 (list->vector p))) (gimp-selection-feather i 1.5) (fillsel i l '(214 240 255)) (below i l (string-append nm " kinara") '(40 70 110) 2 0.6 80 0 0) (let ((h (lay i (string-append nm " chamak") 95 N))) (ell i h (- x (* 2.5 s)) (- y (* 1 s)) (* 2.4 s) (* 3 s) '(255 255 255)))))
; window light on the wall
(define (panes i nm pts col op r) (let ((l (lay i nm op SC))) (for-each (lambda (p) (gimp-image-select-polygon i 0 8 (list->vector p))) pts) (fillsel i l col) (blur i l r) l))
(define (title i s nm font size x y col st)
 (gimp-context-set-foreground col)
 (let* ((l (car (gimp-text-fontname i -1 0 0 s 0 TRUE size 0 font)))) (plug-in-autocrop-layer 1 i l) (gimp-item-set-name l nm) (gimp-image-raise-item-to-top i l) (gimp-layer-set-offsets l x y) (fit l)
  (below i l (string-append nm " kaala border") '(8 6 8) st 0.8 100 0 0) (below i l (string-append nm " chhaya") '(0 0 0) (+ st 4) 16 70 6 12) l))
(define (dark i nm x0 y0 x1 y1 col op) (let ((l (lay i nm op MU))) (gimp-context-set-foreground col) (gimp-context-set-gradient-fg-transparent) (gimp-drawable-edit-gradient-fill l 0 0 FALSE 1 0 TRUE x0 y0 x1 y1) l))
(define (softglow i nm x y r col op) (let ((l (glow i nm x y r col op SC))) (blur i l (* r 0.35)) l))
