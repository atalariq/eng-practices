---
layout: indonesian
lang: id
title: "Menulis Komentar Code Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/comments.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="how-to-write-code-review-comments"></a>

# Menulis Komentar Code Review

<a id="summary"></a>

## Ringkasan

- Bersikap baik.
- Jelaskan alasan Anda.
- Seimbangkan pemberian arahan eksplisit dengan menunjukkan masalah dan membiarkan developer memutuskan solusinya.
- Dorong developer menyederhanakan kode atau menambahkan komentar kode, bukan sekadar menjelaskan kerumitannya kepada Anda.

<a id="courtesy"></a>

## Kesopanan

Secara umum, penting untuk [bersikap sopan dan menghormati](https://chromium.googlesource.com/chromium/src/+/master/docs/cr_respect.md), sekaligus memberikan komentar yang jelas dan membantu developer yang kodenya Anda tinjau. Salah satu caranya adalah memastikan komentar selalu membahas *kode*, bukan *developer*. Anda tidak harus selalu mengikuti cara ini, tetapi pastikan menggunakannya ketika menyampaikan sesuatu yang berpotensi menyinggung atau menimbulkan perdebatan. Contohnya:

Buruk: “Mengapa **Anda** menggunakan thread di sini padahal jelas tidak ada manfaat concurrency yang bisa diperoleh?”

Baik: “Model concurrency di sini menambah kompleksitas sistem tanpa manfaat performa nyata yang dapat saya lihat. Karena tidak ada manfaat performa, sebaiknya kode ini single-threaded, bukan menggunakan beberapa thread.”

## Jelaskan Alasannya {#why}

Salah satu hal yang terlihat dari contoh “baik” di atas adalah bahwa komentar tersebut membantu developer memahami *mengapa* Anda menyampaikannya. Informasi ini tidak selalu perlu dimasukkan dalam komentar review. Namun, terkadang penjelasan tambahan tentang maksud Anda, praktik terbaik yang diikuti, atau cara saran tersebut memperbaiki code health memang diperlukan.

## Memberikan Arahan {#guidance}

**Secara umum, memperbaiki CL merupakan tanggung jawab developer, bukan reviewer.** Anda tidak diwajibkan merancang solusi secara terperinci atau menulis kode untuk developer.

Namun, ini tidak berarti reviewer boleh bersikap tidak membantu. Secara umum, seimbangkan antara menunjukkan masalah dan memberikan arahan langsung. Menunjukkan masalah lalu membiarkan developer memutuskan solusinya sering membantu developer belajar dan memudahkan code review. Cara ini juga dapat menghasilkan solusi lebih baik karena developer lebih dekat dengan kode tersebut daripada reviewer.

Namun, terkadang instruksi langsung, saran, atau bahkan kode lebih membantu. Tujuan utama code review adalah menghasilkan CL sebaik mungkin. Tujuan sekundernya adalah meningkatkan keterampilan developer agar seiring waktu mereka semakin sedikit memerlukan review.

Ingat bahwa orang belajar melalui penguatan atas hal yang sudah mereka lakukan dengan baik, bukan hanya dari hal yang masih bisa diperbaiki. Jika Anda menemukan sesuatu yang disukai dalam CL, komentari juga! Misalnya, developer merapikan algoritma yang berantakan, menambahkan test coverage yang patut dicontoh, atau Anda sebagai reviewer mempelajari sesuatu dari CL itu. Seperti pada komentar lain, sertakan [alasan](#why) Anda menyukainya agar developer semakin terdorong melanjutkan praktik baik tersebut.

## Tandai Tingkat Kepentingan Komentar {#label-comment-severity}

Pertimbangkan memberi label tingkat kepentingan komentar untuk membedakan perubahan wajib dari panduan atau saran.

Berikut beberapa contohnya:

> Nit: Ini hal kecil. Secara teknis sebaiknya dilakukan, tetapi dampaknya tidak besar.
>
> Optional (atau Consider): Menurut saya ini mungkin ide yang baik, tetapi tidak benar-benar diwajibkan.
>
> FYI: Saya tidak mengharapkan Anda melakukannya dalam CL ini, tetapi hal ini mungkin menarik untuk dipikirkan nanti.

Cara ini memperjelas maksud review dan membantu penulis memprioritaskan komentar. Ini juga membantu menghindari kesalahpahaman. Misalnya, tanpa label, penulis mungkin menganggap semua komentar wajib ditindaklanjuti, padahal sebagian hanya bersifat informatif atau opsional.

## Menerima Penjelasan {#explanations}

Jika Anda meminta developer menjelaskan kode yang tidak Anda pahami, biasanya hal itu sebaiknya menghasilkan **penulisan ulang kode agar lebih jelas**. Terkadang, menambahkan komentar pada kode juga merupakan respons yang tepat, selama komentar tersebut tidak sekadar menjelaskan kode yang terlalu kompleks.

**Penjelasan yang hanya ditulis dalam tool code review tidak membantu pembaca kode berikutnya.** Cara ini hanya dapat diterima dalam beberapa keadaan, misalnya ketika Anda meninjau bagian yang kurang Anda kenal dan developer menjelaskan sesuatu yang sebenarnya sudah diketahui pembaca pada umumnya.

Berikutnya: [Menghadapi Penolakan dalam Code Review](pushback.md)
