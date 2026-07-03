# TinyLisp

Minimal Lisp interpreter in ~60 lines of Python, with an in-browser REPL.

## Features

- **Python REPL** — `tinylisp.py` for terminal use
- **Browser REPL** — `index.html` をそのまま開くだけ（サーバ不要）
- `define`, `lambda`, `if`, `begin`, `quote` をサポート
- マンデルブロ集合を描けるくらいには動く

## Quick Start

```bash
# REPL
python tinylisp.py

# ファイル実行
python tinylisp.py mandelbrot.l
```

ブラウザ版は `index.html` を開くだけ。

## Example

```lisp
(define square (lambda (x) (* x x)))
(square 9)
; => 81

(define fact (lambda (n) (if (= n 0) 1 (* n (fact (- n 1))))))
(fact 10)
; => 3628800
```

## License

[MIT](LICENSE)
