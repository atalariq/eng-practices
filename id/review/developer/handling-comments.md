---
layout: indonesian
lang: id
title: "Menanggapi Komentar Reviewer"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/developer/handling-comments.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="how-to-handle-reviewer-comments"></a>

# Menanggapi Komentar Reviewer

Setelah Anda mengirimkan CL untuk ditinjau, reviewer kemungkinan akan memberikan beberapa komentar. Berikut beberapa hal berguna tentang cara menanggapinya.

## Jangan Dianggap sebagai Serangan Pribadi {#personal}

Tujuan review adalah menjaga kualitas codebase dan produk kami. Ketika reviewer mengkritik kode Anda, anggaplah itu sebagai upaya membantu Anda, codebase, dan Google, bukan serangan pribadi terhadap diri atau kemampuan Anda.

Terkadang reviewer merasa frustrasi dan mengungkapkannya melalui komentar. Ini bukan praktik yang baik bagi reviewer, tetapi sebagai developer Anda sebaiknya siap menghadapinya. Tanyakan pada diri sendiri, “Hal konstruktif apa yang sebenarnya ingin disampaikan reviewer?” Lalu tanggapi seolah-olah itulah yang mereka katakan.

**Jangan pernah menanggapi komentar code review dalam keadaan marah.** Itu merupakan pelanggaran serius terhadap etika profesional dan akan tersimpan selamanya dalam tool code review. Jika Anda terlalu marah atau kesal untuk merespons dengan baik, tinggalkan komputer sejenak atau kerjakan hal lain sampai cukup tenang untuk membalas dengan sopan.

Secara umum, jika reviewer tidak memberikan feedback secara konstruktif dan sopan, jelaskan hal itu secara langsung. Jika Anda tidak dapat berbicara langsung atau melalui panggilan video, kirim email pribadi. Jelaskan dengan baik apa yang tidak Anda sukai dan perubahan sikap seperti apa yang Anda harapkan. Jika tanggapannya dalam diskusi pribadi itu juga tidak konstruktif, atau diskusinya tidak menghasilkan dampak yang diharapkan, lakukan eskalasi kepada manajer bila perlu.

## Perbaiki Kodenya {#code}

Jika reviewer mengatakan tidak memahami sesuatu dalam kode Anda, respons pertama sebaiknya memperjelas kode itu sendiri. Jika kode tidak dapat diperjelas, tambahkan komentar kode yang menjelaskan alasan keberadaannya. Hanya jika komentar semacam itu terasa tidak berguna, respons Anda sebaiknya berupa penjelasan dalam tool code review.

Jika reviewer tidak memahami suatu bagian kode, pembaca lain di masa depan kemungkinan juga tidak akan memahaminya. Menulis jawaban dalam tool code review tidak membantu pembaca kode berikutnya, sedangkan memperjelas kode atau menambahkan komentar kode akan membantu mereka.

## Berpikir Kolaboratif {#think}

Menulis CL bisa membutuhkan banyak usaha. Mengirimkannya untuk review sering terasa memuaskan: pekerjaan seolah sudah selesai dan Anda cukup yakin tidak perlu mengerjakan apa pun lagi. Menerima komentar yang meminta perubahan bisa membuat frustrasi, terutama jika Anda tidak setuju.

Pada saat seperti ini, ambil jeda dan pertimbangkan apakah reviewer memberikan feedback berharga yang akan membantu codebase dan Google. Pertanyaan pertama kepada diri sendiri sebaiknya selalu, “Apakah saya memahami apa yang diminta reviewer?”

Jika belum dapat menjawabnya, minta penjelasan kepada reviewer.

Jika Anda memahami komentarnya tetapi tidak setuju, penting untuk berpikir secara kolaboratif, bukan konfrontatif atau defensif:

```txt {.bad}
Bad: "No, I'm not going to do that."
```

```txt {.good}
Good: "I went with X because of [these pros/cons] with [these tradeoffs]
My understanding is that using Y would be worse because of [these reasons].
Are you suggesting that Y better serves the original tradeoffs, that we should
weigh the tradeoffs differently, or something else?"
```

Ingat, **[kesopanan dan rasa hormat](https://chromium.googlesource.com/chromium/src/+/master/docs/cr_respect.md) sebaiknya selalu menjadi prioritas utama**. Jika tidak setuju dengan reviewer, cari cara untuk bekerja sama: minta penjelasan, diskusikan kelebihan dan kekurangan, lalu jelaskan mengapa cara Anda lebih baik bagi codebase, pengguna, dan/atau Google.

Terkadang, Anda mengetahui sesuatu tentang pengguna, codebase, atau CL yang tidak diketahui reviewer. [Perbaiki kode](#code) bila sesuai, dan ajak reviewer berdiskusi dengan memberikan lebih banyak konteks. Biasanya, Anda dan reviewer dapat mencapai kesepakatan berdasarkan fakta teknis.

## Menyelesaikan Konflik {#conflicts}

Langkah pertama untuk menyelesaikan konflik sebaiknya selalu mencoba mencapai kesepakatan dengan reviewer. Jika tidak tercapai, lihat [Standar Code Review](../reviewer/standard.md), yang memberikan prinsip untuk situasi tersebut.
