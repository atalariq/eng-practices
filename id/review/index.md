---
layout: indonesian
lang: id
title: "Pengantar"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/index.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

## Pengantar {#intro}

Code review adalah proses ketika seseorang selain penulis suatu kode memeriksa kode tersebut.

Di Google, kami menggunakan code review untuk menjaga kualitas kode dan produk kami.

Dokumentasi ini merupakan penjelasan acuan resmi tentang proses dan kebijakan code review Google.

Halaman ini memberikan gambaran umum proses code review kami. Ada dua dokumen besar lain yang menjadi bagian dari panduan ini:

- **[Cara Melakukan Code Review](reviewer/index.md)**: Panduan terperinci untuk reviewer.
- **[Panduan Penulis CL](developer/index.md)**: Panduan terperinci untuk developer yang CL-nya sedang menjalani review.

## Apa yang Diperiksa Reviewer? {#look_for}

Code review sebaiknya memeriksa:

- **Desain**: Apakah kode dirancang dengan baik dan sesuai untuk sistem Anda?
- **Fungsionalitas**: Apakah kode berperilaku sesuai dengan maksud penulisnya? Apakah perilaku kode tersebut baik bagi penggunanya?
- **Kompleksitas**: Dapatkah kode dibuat lebih sederhana? Apakah developer lain akan mudah memahami dan menggunakan kode ini ketika menemukannya nanti?
- **Test**: Apakah kode memiliki automated test yang benar dan dirancang dengan baik?
- **Penamaan**: Apakah developer memilih nama yang jelas untuk variabel, class, method, dan sebagainya?
- **Komentar**: Apakah komentarnya jelas dan bermanfaat?
- **Style**: Apakah kode mengikuti [style guide](http://google.github.io/styleguide/) kami?
- **Dokumentasi**: Apakah developer juga memperbarui dokumentasi yang relevan?

Lihat **[Cara Melakukan Code Review](reviewer/index.md)** untuk informasi selengkapnya.

### Memilih Reviewer Terbaik {#best_reviewers}

Secara umum, carilah reviewer *terbaik* yang mampu menanggapi permintaan review Anda dalam waktu yang wajar.

Reviewer terbaik adalah orang yang dapat memberikan review paling menyeluruh dan tepat untuk kode yang Anda tulis. Biasanya, orang tersebut adalah pemilik kode, yang belum tentu sama dengan orang-orang dalam berkas OWNERS. Terkadang, Anda perlu meminta orang yang berbeda untuk meninjau bagian CL yang berbeda.

Jika Anda menemukan reviewer yang ideal tetapi ia tidak tersedia, setidaknya sertakan ia sebagai CC pada perubahan Anda.

### Review Langsung dan Pair Programming {#in_person}

Jika Anda melakukan pair programming dengan seseorang yang kompeten untuk memberikan code review yang baik atas kode tersebut, kode itu dianggap sudah ditinjau.

Anda juga dapat melakukan code review secara langsung: reviewer mengajukan pertanyaan, sedangkan developer yang membuat perubahan hanya berbicara saat diminta.

## Lihat Juga {#seealso}

- [Cara Melakukan Code Review](reviewer/index.md): Panduan terperinci untuk reviewer.
- [Panduan Penulis CL](developer/index.md): Panduan terperinci untuk developer yang CL-nya sedang menjalani review.
