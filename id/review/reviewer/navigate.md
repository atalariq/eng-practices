---
layout: indonesian
lang: id
title: "Menelusuri CL Saat Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/navigate.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="navigating-a-cl-in-review"></a>

# Menelusuri CL Saat Review

<a id="summary"></a>

## Ringkasan

Sekarang Anda sudah mengetahui [apa yang perlu diperiksa](looking-for.md). Lalu, apa cara paling efisien untuk melakukan review yang mencakup beberapa berkas?

1. Apakah perubahannya masuk akal? Apakah [deskripsinya](../developer/cl-descriptions.md) baik?
2. Periksa bagian terpenting terlebih dahulu. Apakah desainnya secara keseluruhan baik?
3. Periksa bagian CL lainnya dalam urutan yang sesuai.

## Langkah Pertama: Lihat Perubahan secara Menyeluruh {#step_one}

Baca [deskripsi CL](../developer/cl-descriptions.md) dan pahami apa yang dilakukan CL secara umum. Apakah perubahan ini memang masuk akal? Jika perubahan tersebut seharusnya tidak dilakukan sejak awal, segera tanggapi dengan penjelasan alasannya. Saat menolak perubahan seperti ini, sebaiknya sarankan juga apa yang seharusnya dilakukan developer.

Misalnya, Anda dapat mengatakan, “Sepertinya Anda sudah berusaha keras mengerjakan ini, terima kasih! Namun, kami sebenarnya sedang mengarah pada penghapusan sistem FooWidget yang Anda ubah di sini, jadi untuk saat ini kami tidak ingin menambahkan perubahan baru padanya. Bagaimana jika Anda melakukan refactoring pada class BarWidget kami yang baru?”

Perhatikan bahwa reviewer bukan hanya menolak CL dan memberikan alternatif, tetapi juga melakukannya dengan *sopan*. Kesopanan seperti ini penting karena kami ingin menunjukkan bahwa kami saling menghormati sebagai developer, sekalipun tidak sependapat.

Jika Anda menerima lebih dari beberapa CL yang berisi perubahan yang tidak diinginkan, pertimbangkan memperbaiki proses pengembangan tim atau proses yang dipublikasikan bagi kontributor eksternal, agar komunikasi lebih banyak dilakukan sebelum CL ditulis. Lebih baik mengatakan “tidak” sebelum seseorang menghabiskan banyak usaha untuk pekerjaan yang kemudian harus dibuang atau ditulis ulang secara besar-besaran.

## Langkah Kedua: Periksa Bagian Utama CL {#step_two}

Temukan berkas yang menjadi bagian “utama” CL. Sering kali ada satu berkas dengan perubahan logis paling banyak yang menjadi bagian terbesarnya. Periksa bagian utama ini terlebih dahulu. Cara ini memberikan konteks untuk bagian-bagian kecil dan umumnya mempercepat code review. Jika CL terlalu besar sehingga Anda sulit menentukan bagian utamanya, tanyakan kepada developer apa yang perlu diperiksa terlebih dahulu, atau minta mereka [memecahnya menjadi beberapa CL](../developer/small-cls.md).

Jika menemukan masalah desain besar pada bagian ini, segera kirim komentarnya, meskipun saat ini Anda belum punya waktu untuk memeriksa sisanya. Bahkan, memeriksa bagian lainnya mungkin hanya membuang waktu. Jika masalah desain cukup besar, banyak kode lain yang sedang ditinjau akan dihapus sehingga tidak lagi relevan.

Ada dua alasan utama mengapa komentar tentang masalah desain besar perlu segera dikirim:

- Developer sering mengirim CL, lalu langsung memulai pekerjaan baru yang bergantung pada CL itu sambil menunggu review. Jika CL yang Anda tinjau memiliki masalah desain besar, mereka juga harus mengerjakan ulang CL berikutnya. Temukan masalah tersebut sebelum terlalu banyak pekerjaan tambahan dibangun di atas desain yang bermasalah.
- Perubahan desain besar membutuhkan waktu lebih lama daripada perubahan kecil. Hampir semua developer memiliki tenggat. Agar tenggat terpenuhi sekaligus kualitas kode terjaga, developer perlu mulai mengerjakan ulang bagian besar CL sesegera mungkin.

## Langkah Ketiga: Periksa Sisa CL dalam Urutan yang Sesuai {#step_three}

Setelah memastikan tidak ada masalah desain besar pada CL secara keseluruhan, tentukan urutan logis untuk memeriksa berkas sambil memastikan tidak ada yang terlewat. Biasanya, setelah memeriksa berkas utama, cara paling sederhana adalah memeriksa setiap berkas sesuai urutan yang ditampilkan tool code review. Terkadang, membaca test sebelum kode utama juga membantu karena Anda memperoleh gambaran tentang apa yang seharusnya dilakukan perubahan tersebut.

Berikutnya: [Kecepatan Code Review](speed.md)
