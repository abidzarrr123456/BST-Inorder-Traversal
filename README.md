# BST Inorder Traversal — Analisis Kompleksitas Algoritma (Topik 35)

Aplikasi web berbasis Flask untuk menguji dan membandingkan performa algoritma **Binary Search Tree (BST) Inorder Traversal** (Iteratif vs. Rekursif) menggunakan dataset produk Amazon (`amazon_sample.csv`) berdasarkan kolom rating (`stars`).

## Live Demo
https://bstinordertraversal.pythonanywhere.com

## Anggota Kelompok
* Abidzar Alghifari - 103012500243
* Muhammad Rafiki Hannan - 103012500159
* Arya Awal Ardiansyah - 103012500044

## Struktur File
* `app.py` — Server Flask dan endpoint `/analyze`
* `bst_algo.py` — Implementasi BST Inorder Traversal (Iteratif & Rekursif) serta benchmarking
* `templates/index.html` — Antarmuka web
* `amazon_sample.csv` — Dataset sampel produk Amazon (20.000 baris)
* `requirements.txt` — Daftar dependensi Python

## Cara Menjalankan di Lokal
```bash
pip install -r requirements.txt
python app.py
