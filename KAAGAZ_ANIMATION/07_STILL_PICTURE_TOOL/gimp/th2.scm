; ---- painting light on a figure: gradient that stays inside the figure
(define (inside i l g) (gimp-image-select-item i 2 l) (gimp-selection-invert i) (gimp-drawable-edit-clear g) (gimp-selection-none i) g)
(define (above i l nm op mode) (let ((g (car (gimp-layer-new i W H 1 nm op mode)))) (gimp-image-insert-layer i g 0 (car (gimp-image-get-item-position i l))) g))
(define (shade i l nm col x0 y0 x1 y1 op) (let ((g (above i l nm op MU))) (gimp-context-set-foreground col) (gimp-context-set-gradient-fg-transparent) (gimp-drawable-edit-gradient-fill g 0 0 FALSE 1 0 TRUE x0 y0 x1 y1) (inside i l g)))
(define (lit i l nm col cx cy r op mode) (let ((g (above i l nm op mode))) (gimp-context-set-foreground col) (gimp-context-set-gradient-fg-transparent) (gimp-drawable-edit-gradient-fill g 2 0 FALSE 1 0 TRUE cx cy (+ cx r) cy) (inside i l g)))
(define (fig i f nm x y s ang) (let ((l (img i f nm x y s))) (if (<> ang 0) (set! l (car (gimp-item-transform-rotate l ang TRUE 0 0)))) (fit l) (sharp i l 0.6) (bc l 0.07 0.16) l))
(define (cshadow i l nm col r op dx dy) (below i l nm col 4 r op dx dy))
; glowing ring / circle marker
(define (ring i nm cx cy r w col op) (let ((l (lay i nm op N))) (gimp-image-select-ellipse i 2 (- cx r) (- cy r) (* 2 r) (* 2 r)) (gimp-image-select-ellipse i 1 (- cx (- r w)) (- cy (- r w)) (* 2 (- r w)) (* 2 (- r w))) (fillsel i l col) (below i l (string-append nm " chamak") col 6 22 80 0 0) l))
(define (dust i nm n col seed op) (let ((l (lay i nm op SC))) (srand seed) (let loop ((k 0)) (if (< k n) (begin (let ((x (rand W)) (y (rand H)) (r (+ 1 (rand 4)))) (gimp-image-select-ellipse i 2 x y (* 2 r) (* 2 r)) (fillsel i l col)) (loop (+ k 1))))) (blur i l 2) l))
(define (cone i nm pts col op r) (let ((l (lay i nm op SC))) (poly i pts) (fillsel i l col) (blur i l r) l))
