---
layout: indonesian
lang: id
title: "CL Berukuran Kecil"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/developer/small-cls.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="small-cls"></a>

# CL Berukuran Kecil

## Mengapa Menulis CL Kecil? {#why}

CL kecil dan sederhana:

- **Lebih cepat ditinjau.** Reviewer lebih mudah menyisihkan lima menit beberapa kali untuk meninjau CL kecil daripada menyediakan 30 menit sekaligus untuk satu CL besar.
- **Ditinjau lebih menyeluruh.** Pada perubahan besar, reviewer dan penulis cenderung frustrasi karena banyaknya komentar terperinci yang terus berbalas—terkadang sampai hal penting terlewat atau ditinggalkan.
- **Lebih kecil kemungkinannya memunculkan bug.** Karena perubahannya lebih sedikit, Anda dan reviewer lebih mudah menalar dampak CL serta mengetahui apakah ada bug baru.
- **Lebih sedikit pekerjaan terbuang jika ditolak.** Jika Anda menulis CL sangat besar lalu reviewer menyatakan arahnya secara keseluruhan salah, banyak usaha Anda terbuang.
- **Lebih mudah di-merge.** Mengerjakan CL besar membutuhkan waktu lama, sehingga akan ada banyak konflik saat merge dan Anda perlu sering melakukan merge.
- **Lebih mudah dirancang dengan baik.** Memoles desain dan code health perubahan kecil jauh lebih mudah daripada menyempurnakan seluruh detail perubahan besar.
- **Lebih sedikit terhambat review.** Mengirim bagian-bagian perubahan yang utuh dan mandiri memungkinkan Anda terus menulis kode sambil menunggu review CL saat ini.
- **Lebih mudah di-rollback.** CL besar lebih mungkin menyentuh berkas yang kembali diperbarui setelah CL awal dimasukkan dan sebelum CL rollback dibuat. Ini mempersulit rollback; CL yang masuk di antaranya mungkin juga perlu di-rollback.

Perhatikan bahwa **reviewer berhak langsung menolak perubahan hanya karena ukurannya terlalu besar.** Biasanya mereka akan berterima kasih atas kontribusi Anda, tetapi meminta perubahan itu dipecah menjadi serangkaian perubahan kecil. Memecah perubahan setelah ditulis dapat memerlukan banyak pekerjaan, atau Anda dapat menghabiskan banyak waktu berdebat mengapa reviewer sebaiknya menerima CL besar. Lebih mudah menulis CL kecil sejak awal.

## Seberapa Kecil? {#what-is-small}

<a id="what_is_small"></a> <!-- Keep previous permalink to avoid breaking old links. -->

Secara umum, ukuran CL yang tepat adalah **satu perubahan yang utuh dan mandiri**. Artinya:

- CL membuat perubahan minimal yang menangani **satu hal saja**. Biasanya ini hanya satu bagian dari fitur, bukan seluruh fitur sekaligus. Secara umum, lebih baik membuat CL yang terlalu kecil daripada terlalu besar. Diskusikan dengan reviewer Anda untuk menentukan ukuran yang dapat diterima.
- CL sebaiknya [menyertakan kode test terkait](#test_code).
- Semua yang dibutuhkan reviewer untuk memahami CL, kecuali pengembangan di masa depan, tersedia dalam CL, deskripsinya, codebase yang ada, atau CL yang sudah mereka tinjau.
- Sistem tetap bekerja dengan baik bagi pengguna dan developer setelah CL dimasukkan.
- CL tidak terlalu kecil hingga implikasinya sulit dipahami. Jika menambahkan API baru, Anda sebaiknya menyertakan penggunaannya dalam CL yang sama agar reviewer lebih memahami cara API digunakan. Ini juga mencegah masuknya API yang tidak digunakan.

Tidak ada aturan mutlak tentang ukuran yang “terlalu besar”. Sebanyak 100 baris biasanya merupakan ukuran yang wajar, sedangkan 1000 baris biasanya terlalu besar, tetapi penilaiannya bergantung pada reviewer. Jumlah berkas yang terkena perubahan juga memengaruhi “ukuran”. Perubahan 200 baris dalam satu berkas mungkin dapat diterima, tetapi jika tersebar di 50 berkas, biasanya terlalu besar.

Ingat bahwa meskipun Anda sudah sangat mengenal kode sejak mulai menulisnya, reviewer sering kali belum memiliki konteks. CL yang menurut Anda berukuran wajar mungkin terasa terlalu berat bagi reviewer. Jika ragu, tulis CL yang lebih kecil daripada perkiraan Anda. Reviewer jarang mengeluh menerima CL yang terlalu kecil.

## Kapan CL Besar Dapat Diterima? {#large-okay}

<a id="large_okay"></a> <!-- Keep previous permalink to avoid breaking old links. -->

Ada beberapa situasi ketika perubahan besar tidak terlalu bermasalah:

- Menghapus satu berkas utuh biasanya dapat dihitung sebagai satu baris perubahan karena reviewer tidak membutuhkan waktu lama untuk meninjaunya.
- Terkadang CL besar dihasilkan tool refactoring otomatis yang Anda percayai sepenuhnya. Tugas reviewer hanya memverifikasi dan memastikan bahwa perubahan tersebut memang diinginkan. CL seperti ini dapat lebih besar, meskipun beberapa pertimbangan sebelumnya, seperti merge dan test, tetap berlaku.

## Menulis CL Kecil secara Efisien {#efficiently}

Jika Anda menulis CL kecil lalu menunggu reviewer menyetujuinya sebelum menulis CL berikutnya, banyak waktu akan terbuang. Karena itu, cari cara bekerja yang tidak membuat Anda terhambat saat menunggu review. Misalnya, kerjakan beberapa proyek sekaligus, cari reviewer yang siap segera meninjau, lakukan review langsung, lakukan pair programming, atau pecah CL dengan cara yang memungkinkan Anda langsung melanjutkan pekerjaan.

## Memecah CL {#splitting}

Saat memulai pekerjaan yang terdiri atas beberapa CL dengan kemungkinan dependency di antaranya, sering kali bermanfaat untuk memikirkan pembagian dan pengaturan CL secara garis besar sebelum mulai menulis kode.

Selain memudahkan Anda sebagai penulis mengelola dan mengatur CL, ini juga memudahkan reviewer, sehingga code review menjadi lebih efisien.

Berikut beberapa strategi memecah pekerjaan menjadi beberapa CL.

### Menumpuk Perubahan yang Saling Melanjutkan {#stacking}

Salah satu cara memecah CL tanpa menghambat pekerjaan adalah menulis satu CL kecil, mengirimkannya untuk review, lalu langsung menulis CL lain yang *didasarkan pada* CL pertama. Sebagian besar sistem version control menyediakan cara untuk melakukannya.

### Memecah Berdasarkan Berkas {#splitting-files}

Cara lain adalah membagi CL berdasarkan kelompok berkas yang membutuhkan reviewer berbeda, tetapi masing-masing tetap merupakan perubahan yang utuh dan mandiri.

Contohnya, kirim satu CL untuk perubahan protocol buffer dan CL lain untuk perubahan kode yang menggunakan proto tersebut. CL proto harus dimasukkan sebelum CL kode, tetapi keduanya dapat ditinjau bersamaan. Jika melakukan ini, mungkin ada baiknya Anda memberi tahu kedua kelompok reviewer tentang CL lainnya agar mereka memahami konteks perubahan.

Contoh lain: kirim satu CL untuk perubahan kode dan CL lain untuk konfigurasi atau eksperimen yang menggunakan kode tersebut. Cara ini juga mempermudah rollback jika diperlukan karena berkas konfigurasi/eksperimen terkadang dikirim ke production lebih cepat daripada perubahan kode.

### Memecah secara Horizontal {#splitting-horizontally}

Pertimbangkan membuat shared code atau stub untuk memisahkan perubahan antarlapisan tech stack. Ini bukan hanya mempercepat pengembangan, tetapi juga mendorong abstraksi antarlapisan.

Contohnya, Anda membuat aplikasi kalkulator dengan lapisan client, API, service, dan data model. Signature proto bersama dapat memisahkan lapisan service dan data model melalui abstraksi. Demikian pula, stub API dapat memisahkan implementasi kode client dari kode service agar keduanya dapat dikembangkan secara mandiri. Gagasan serupa juga dapat diterapkan pada abstraksi yang lebih terperinci di tingkat fungsi atau class.

### Memecah secara Vertikal {#splitting-vertically}

Sebagai pendekatan yang berbeda dari pemisahan horizontal berdasarkan lapisan, Anda dapat memecah kode menjadi fitur vertikal full-stack yang lebih kecil. Setiap fitur dapat menjadi jalur implementasi mandiri yang berjalan paralel. Dengan begitu, sebagian jalur dapat terus berjalan sementara yang lain menunggu review atau feedback.

Kembali ke contoh kalkulator pada [Memecah secara Horizontal](#splitting-horizontally). Sekarang Anda ingin mendukung operator baru seperti perkalian dan pembagian. Anda dapat memisahkan implementasi perkalian dan pembagian sebagai fitur vertikal atau subfitur terpisah, meskipun keduanya mungkin memiliki bagian yang sama, seperti style tombol atau logika validasi bersama.

### Memecah secara Horizontal dan Vertikal {#splitting-grid}

Lebih lanjut, Anda dapat menggabungkan kedua pendekatan tersebut dan menyusun rencana implementasi seperti berikut, dengan setiap sel menjadi CL mandiri. Mulai dari model di bagian bawah, lalu bergerak ke client:

| Lapisan | Fitur: Perkalian | Fitur: Pembagian |
| ------- | ------------------------- | ------------------------------- |
| Client | Tambahkan tombol | Tambahkan tombol |
| API | Tambahkan endpoint | Tambahkan endpoint |
| Service | Implementasikan transformasi | Gunakan logika transformasi bersama dengan perkalian |
| Model | Tambahkan definisi proto | Tambahkan definisi proto |

## Pisahkan Refactoring {#refactoring}

Biasanya, refactoring sebaiknya dikerjakan dalam CL terpisah dari perubahan fitur atau perbaikan bug. Misalnya, memindahkan dan mengganti nama class sebaiknya berada dalam CL berbeda dari perbaikan bug pada class itu. Reviewer jauh lebih mudah memahami perubahan dalam setiap CL jika keduanya dipisahkan.

Namun, perapian kecil seperti memperbaiki nama variabel lokal dapat disertakan dalam CL perubahan fitur atau perbaikan bug. Developer dan reviewer menentukan kapan refactoring cukup besar sehingga akan mempersulit review jika dimasukkan ke CL saat ini.

## Sertakan Kode Test Terkait dalam CL yang Sama {#test-code}

<a id="test_code"></a> <!-- Keep previous permalink to avoid breaking old links. -->

CL sebaiknya menyertakan kode test terkait. Ingat bahwa [ukuran kecil](#what-is-small) di sini merujuk pada gagasan bahwa CL sebaiknya terfokus, bukan sekadar jumlah baris.

Semua perubahan Google diharapkan memiliki test.

CL yang menambahkan atau mengubah logika sebaiknya disertai test baru atau test yang diperbarui untuk perilaku baru tersebut. CL refactoring murni yang tidak dimaksudkan mengubah perilaku juga sebaiknya tercakup oleh test. Idealnya test tersebut sudah ada, tetapi jika belum, Anda sebaiknya menambahkannya.

Perubahan test yang *mandiri* dapat masuk lebih dahulu dalam CL terpisah, seperti dalam [panduan refactoring](#refactoring). Ini mencakup:

* Memvalidasi kode yang sudah ada dan sudah dimasukkan dengan test baru.
    * Memastikan logika penting tercakup oleh test.
    * Meningkatkan keyakinan terhadap refactoring berikutnya pada kode yang terdampak. Misalnya, jika ingin melakukan refactoring pada kode yang belum tercakup test, memasukkan CL test *sebelum* CL refactoring dapat memvalidasi bahwa perilaku yang diuji tetap sama sebelum dan sesudah refactoring.
* Melakukan refactoring pada kode test, misalnya menambahkan fungsi bantu.
* Menambahkan kode test framework yang lebih besar, misalnya integration test.

## Jangan Merusak Build {#break}

Jika memiliki beberapa CL yang saling bergantung, Anda perlu memastikan seluruh sistem tetap bekerja setelah setiap CL dimasukkan. Jika tidak, Anda mungkin merusak build bagi semua rekan developer selama beberapa menit di antara pemasukan CL, atau bahkan lebih lama jika hal tak terduga terjadi saat memasukkan CL berikutnya.

## Tidak Bisa Dibuat Cukup Kecil {#cant}

Terkadang Anda menghadapi situasi ketika CL seolah *harus* besar. Kenyataannya, hal itu jarang sekali terjadi. Penulis yang terbiasa membuat CL kecil hampir selalu dapat memecah fungsionalitas menjadi serangkaian perubahan kecil.

Sebelum menulis CL besar, pertimbangkan apakah mendahuluinya dengan CL yang hanya berisi refactoring dapat membuka jalan untuk implementasi yang lebih rapi. Diskusikan dengan rekan tim apakah ada yang punya gagasan untuk mengimplementasikan fungsionalitas tersebut melalui CL kecil.

Jika semua pilihan ini gagal, yang seharusnya sangat jarang terjadi, minta persetujuan reviewer terlebih dahulu untuk meninjau CL besar agar mereka tahu apa yang akan datang. Dalam situasi ini, bersiaplah menjalani proses review yang lama, waspadai penambahan bug, dan lebih teliti dalam menulis test.

Berikutnya: [Menanggapi Komentar Reviewer](handling-comments.md)
