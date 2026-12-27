---
layout: indonesian
lang: id
title: "Menulis Deskripsi CL yang Baik"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/developer/cl-descriptions.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="writing-good-cl-descriptions"></a>

# Menulis Deskripsi CL yang Baik

Deskripsi CL merupakan catatan perubahan yang terbuka dan perlu menyampaikan:

1. **Apa** perubahan yang dibuat? Ringkas perubahan utama agar pembaca memahami apa yang berubah tanpa perlu membaca seluruh CL.

1. **Mengapa** perubahan ini dibuat? Konteks apa yang Anda ketahui sebagai penulis saat membuat perubahan? Apakah ada keputusan yang Anda ambil tetapi tidak terlihat dalam source code? Dan sebagainya.

Deskripsi CL akan menjadi bagian permanen dari riwayat version control kami dan mungkin dibaca ratusan orang selama bertahun-tahun.

Developer di masa depan akan mencari CL Anda berdasarkan deskripsinya. Seseorang mungkin mencari perubahan Anda karena samar-samar mengingat relevansinya, tetapi tidak ingat detailnya. Jika semua informasi penting hanya ada dalam kode, bukan deskripsi, menemukan CL Anda akan jauh lebih sulit.

Setelah CL ditemukan, apakah mereka dapat memahami *mengapa* perubahan itu dibuat? Membaca source code dapat menunjukkan apa yang dilakukan software, tetapi belum tentu menjelaskan alasan keberadaannya. Akibatnya, developer berikutnya lebih sulit menentukan apakah mereka boleh memindahkan [pagar Chesterton](https://abseil.io/resources/swe-book/html/ch03.html#understand_context).

Deskripsi CL yang ditulis dengan baik akan membantu engineer di masa depan—terkadang termasuk Anda sendiri!

## Baris Pertama {#first-line}

<a id="firstline"></a> <!-- Keep previous permalink to avoid breaking old links. -->

* Ringkasan singkat tentang apa yang dilakukan.
* Kalimat lengkap yang ditulis seperti perintah.
* Diikuti baris kosong.

**Baris pertama** deskripsi CL sebaiknya berupa ringkasan singkat tentang *apa yang secara spesifik dilakukan CL*, lalu diikuti baris kosong. Baris ini muncul dalam ringkasan riwayat version control. Karena itu, isinya sebaiknya cukup informatif agar pencari kode di masa depan tidak perlu membaca CL atau seluruh deskripsinya untuk memahami apa yang sebenarnya *dilakukan* CL atau perbedaannya dari CL lain. Dengan kata lain, baris pertama sebaiknya dapat berdiri sendiri agar pembaca lebih cepat menelusuri riwayat kode.

Usahakan baris pertama singkat, terfokus, dan langsung ke pokok persoalan. Kejelasan dan manfaat bagi pembaca sebaiknya menjadi perhatian utama.

Secara tradisi, baris pertama deskripsi CL berupa kalimat lengkap yang ditulis seperti perintah atau kalimat imperatif. Misalnya, tulis \"**Hapus** RPC FizzBuzz dan **ganti** dengan sistem baru.\" alih-alih \"**Menghapus** RPC FizzBuzz dan **menggantinya** dengan sistem baru.\" Namun, bagian deskripsi lainnya tidak harus berupa kalimat imperatif.

## Isi yang Informatif {#informative}

[Baris pertama](#first-line) sebaiknya berupa ringkasan singkat dan terfokus, sedangkan bagian lain menjelaskan detail dan informasi tambahan yang dibutuhkan pembaca untuk memahami changelist secara utuh. Isinya dapat mencakup penjelasan singkat tentang masalah yang diselesaikan dan alasan pendekatan ini paling tepat. Kekurangan pendekatan tersebut, jika ada, sebaiknya disebutkan. Jika relevan, sertakan informasi latar belakang seperti nomor bug, hasil benchmark, dan tautan dokumen desain.

Jika menyertakan tautan ke sumber eksternal, pertimbangkan bahwa pembaca berikutnya mungkin tidak dapat mengaksesnya karena pembatasan akses atau kebijakan retensi. Sebisa mungkin, sertakan konteks yang cukup agar reviewer dan pembaca berikutnya memahami CL.

CL kecil pun tetap memerlukan perhatian pada detail. Jelaskan konteks CL tersebut.

## Deskripsi CL yang Buruk {#bad}

“Perbaiki bug” bukan deskripsi CL yang memadai. Bug apa? Apa yang Anda lakukan untuk memperbaikinya? Contoh buruk lainnya:

- “Perbaiki build.”
- “Tambahkan patch.”
- “Memindahkan kode dari A ke B.”
- “Tahap 1.”
- “Tambahkan fungsi bantu.”
- “hapus URL aneh.”

Sebagian contoh tersebut benar-benar pernah digunakan sebagai deskripsi CL. Meski singkat, deskripsi itu tidak memberikan cukup informasi yang berguna.

## Deskripsi CL yang Baik {#good}

Berikut beberapa contoh deskripsi yang baik.

### Perubahan Fungsionalitas {#functionality-change}

Contoh:

> RPC: Hapus batas ukuran freelist pesan server RPC.
>
> Server seperti FizzBuzz memiliki pesan yang sangat besar dan akan memperoleh manfaat dari penggunaan ulang. Perbesar freelist, lalu tambahkan goroutine yang membebaskan entri freelist secara bertahap agar server yang menganggur pada akhirnya melepaskan seluruh entri freelist.

Beberapa kata pertama menjelaskan apa yang sebenarnya dilakukan CL. Bagian berikutnya membahas masalah yang diselesaikan, alasan solusi ini baik, dan sedikit informasi tambahan tentang implementasinya.

### Refactoring {#refactoring}

Contoh:

> Buat Task dengan TimeKeeper agar dapat menggunakan method TimeStr dan Now miliknya.
>
> Tambahkan method Now ke Task agar getter borglet() dapat dihapus; sebelumnya, getter ini hanya digunakan OOMCandidate untuk memanggil method Now milik borglet. Perubahan ini menggantikan method pada Borglet yang mendelegasikan pekerjaan ke TimeKeeper.
>
> Memungkinkan Task menyediakan Now merupakan langkah untuk menghilangkan dependency pada Borglet. Pada akhirnya, komponen yang bergantung pada pengambilan Now dari Task sebaiknya diubah agar langsung menggunakan TimeKeeper. Namun, cara ini dipilih untuk mengakomodasi refactoring secara bertahap.
>
> Melanjutkan tujuan jangka panjang untuk melakukan refactoring pada hierarki Borglet.

Baris pertama menjelaskan apa yang dilakukan CL dan perbedaannya dari kondisi sebelumnya. Bagian berikutnya membahas implementasi spesifik, konteks CL, kenyataan bahwa solusinya belum ideal, dan kemungkinan arah selanjutnya. Deskripsi ini juga menjelaskan *mengapa* perubahan dibuat.

<a id="small-cl-that-needs-some-context"></a>

### CL Kecil yang Memerlukan Konteks

Contoh:

> Buat build rule Python3 untuk status.py.
>
> Dengan ini, pengguna yang sudah memakainya sebagai Python3 dapat bergantung pada rule yang berada di dekat build rule status asli, bukan di tempat lain dalam tree mereka sendiri. Ini mendorong pengguna baru memilih Python3 jika memungkinkan, alih-alih Python2, dan sangat menyederhanakan beberapa tool otomatis untuk refactoring berkas build yang sedang dikembangkan.

Kalimat pertama menjelaskan apa yang sebenarnya dilakukan. Bagian selanjutnya menjelaskan *mengapa* perubahan dibuat dan memberikan banyak konteks kepada reviewer.

## Menggunakan Tag {#tags}

Tag adalah label yang dimasukkan secara manual untuk mengelompokkan CL. Tag dapat didukung tool atau hanya digunakan berdasarkan kebiasaan tim.

Contohnya:

- "[tag]"
- "[a longer tag]"
- "#tag"
- "tag:"

Penggunaan tag bersifat opsional.

Saat menambahkan tag, pertimbangkan apakah tempat yang tepat ada di [isi deskripsi](#informative) atau [baris pertama](#first-line). Batasi penggunaan tag pada baris pertama karena dapat mengaburkan isi.

Contoh dengan dan tanpa tag:

``` {.good}
// Tags are okay in the first line if kept short.
[banana] Peel the banana before eating.

// Tags can be inlined in content.
Peel the #banana before eating.

// Tags are optional.
Peel the banana before eating.

// Multiple tags are acceptable if kept short.
#banana #apple: Assemble a fruit basket.

// Tags can go anywhere in the CL description.
> Assemble a fruit basket.
>
> #banana #apple
```

``` {.bad}
// Too many tags (or tags that are too long) overwhelm the first line.
//
// Instead, consider whether the tags can be moved into the description body
// and/or shortened.
[banana peeler factory factory][apple picking service] Assemble a fruit basket.
```

<a id="generated-cl-descriptions"></a>

## Deskripsi CL yang Dihasilkan Tool

Sebagian CL dihasilkan oleh tool. Sebisa mungkin, deskripsinya sebaiknya juga mengikuti saran di sini: baris pertama singkat, terfokus, dan dapat berdiri sendiri; isi deskripsi memuat detail informatif yang membantu reviewer dan pencari kode di masa depan memahami dampak setiap CL.

<a id="review-the-description-before-submitting-the-cl"></a>

## Tinjau Deskripsi Sebelum Memasukkan CL

CL dapat berubah secara signifikan selama review. Meninjau kembali deskripsi sebelum memasukkan CL dapat bermanfaat untuk memastikan deskripsinya masih mencerminkan apa yang dilakukan CL.

Berikutnya: [CL Berukuran Kecil](small-cls.md)
