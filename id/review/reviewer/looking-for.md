---
layout: indonesian
lang: id
title: "Hal yang Perlu Diperiksa dalam Code Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/looking-for.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="what-to-look-for-in-a-code-review"></a>

# Hal yang Perlu Diperiksa dalam Code Review

Catatan: Selalu pertimbangkan [Standar Code Review](standard.md) saat menilai setiap hal berikut.

<a id="design"></a>

## Desain

Hal terpenting dalam review adalah desain CL secara keseluruhan. Apakah interaksi antarbagian kode masuk akal? Apakah perubahan ini seharusnya ada dalam codebase Anda atau dalam library? Apakah integrasinya dengan bagian sistem lain baik? Apakah sekarang waktu yang tepat untuk menambahkan fungsionalitas ini?

<a id="functionality"></a>

## Fungsionalitas

Apakah CL melakukan apa yang dimaksud developer? Apakah maksud developer tersebut baik bagi pengguna kode ini? “Pengguna” biasanya mencakup pengguna akhir, ketika terdampak perubahan, dan developer yang akan “menggunakan” kode ini nanti.

Umumnya, kami mengharapkan developer menguji CL dengan cukup baik agar sudah bekerja dengan benar ketika sampai pada code review. Namun, sebagai reviewer, Anda sebaiknya tetap memikirkan edge case, mencari masalah concurrency, mencoba berpikir seperti pengguna, dan memastikan tidak ada bug yang terlihat hanya dengan membaca kode.

Anda *boleh* memvalidasi CL jika ingin. Pemeriksaan perilaku CL oleh reviewer paling penting ketika perubahan berdampak langsung pada pengguna, seperti **perubahan UI**. Sulit memahami dampak sebagian perubahan terhadap pengguna hanya dengan membaca kode. Untuk perubahan seperti itu, Anda dapat meminta developer mendemonstrasikan fungsionalitasnya jika menerapkan patch CL dan mencobanya sendiri terlalu merepotkan.

Fungsionalitas juga sangat penting diperhatikan ketika CL memuat **parallel programming** yang secara teori dapat menyebabkan deadlock atau race condition. Masalah seperti ini sangat sulit ditemukan hanya dengan menjalankan kode. Biasanya, seseorang—baik developer maupun reviewer—perlu memikirkannya dengan cermat untuk memastikan tidak ada masalah baru. Perhatikan bahwa ini juga alasan yang baik untuk tidak menggunakan model concurrency yang memungkinkan race condition atau deadlock: model tersebut dapat membuat code review dan pemahaman kode menjadi sangat rumit.

<a id="complexity"></a>

## Kompleksitas

Apakah CL lebih kompleks daripada yang diperlukan? Periksa pada setiap tingkat CL: apakah suatu baris terlalu kompleks? Apakah fungsi terlalu kompleks? Apakah class terlalu kompleks? “Terlalu kompleks” biasanya berarti **“tidak dapat dipahami dengan cepat oleh pembaca kode”**. Ini juga dapat berarti **“developer kemungkinan akan memunculkan bug ketika mencoba memanggil atau mengubah kode ini”**.

Salah satu bentuk kompleksitas adalah **over-engineering**, ketika developer membuat kode lebih generik daripada yang diperlukan atau menambahkan fungsionalitas yang belum dibutuhkan sistem. Reviewer sebaiknya sangat waspada terhadap over-engineering. Dorong developer menyelesaikan masalah yang diketahui perlu diselesaikan *sekarang*, bukan masalah yang menurut perkiraan developer *mungkin* perlu diselesaikan nanti. Masalah masa depan sebaiknya diselesaikan setelah benar-benar muncul dan bentuk serta kebutuhannya terlihat nyata.

<a id="tests"></a>

## Test

Minta unit test, integration test, atau end-to-end test sesuai perubahan. Secara umum, test sebaiknya ditambahkan dalam CL yang sama dengan kode production, kecuali CL menangani [keadaan darurat](../emergencies.md).

Pastikan test dalam CL benar, masuk akal, dan bermanfaat. Test tidak menguji dirinya sendiri, dan kami jarang menulis test untuk test. Seseorang harus memastikan test tersebut valid.

Apakah test benar-benar akan gagal ketika kode rusak? Jika kode yang diuji berubah, apakah test akan mulai menghasilkan false positive? Apakah setiap test membuat assertion yang sederhana dan berguna? Apakah test dibagi dengan tepat ke beberapa method test?

Ingat bahwa test juga merupakan kode yang perlu dipelihara. Jangan menerima kompleksitas dalam test hanya karena test bukan bagian dari binary utama.

<a id="naming"></a>

## Penamaan

Apakah developer memilih nama yang baik untuk semuanya? Nama yang baik cukup panjang untuk menjelaskan sepenuhnya apa suatu elemen itu atau apa yang dilakukannya, tetapi tidak terlalu panjang hingga sulit dibaca.

<a id="comments"></a>

## Komentar

Apakah developer menulis komentar yang jelas dalam bahasa Inggris yang mudah dipahami? Apakah semua komentar benar-benar diperlukan? Biasanya komentar bermanfaat jika **menjelaskan mengapa** kode ada, bukan *apa* yang dilakukan kode. Jika kode belum cukup jelas untuk menjelaskan dirinya sendiri, kode sebaiknya disederhanakan. Ada pengecualian, misalnya regular expression dan algoritma kompleks sering sangat terbantu oleh komentar yang menjelaskan apa yang dilakukannya. Namun, umumnya komentar digunakan untuk informasi yang tidak mungkin dimuat oleh kode itu sendiri, seperti alasan suatu keputusan.

Memeriksa komentar yang sudah ada sebelum CL ini juga dapat membantu. Mungkin ada TODO yang sekarang dapat dihapus, komentar yang menyarankan agar perubahan ini tidak dilakukan, dan sebagainya.

Perhatikan bahwa komentar berbeda dari *dokumentasi* class, module, atau fungsi. Dokumentasi sebaiknya menjelaskan tujuan kode, cara penggunaannya, dan perilakunya saat digunakan.

<a id="style"></a>

## Style

Di Google, kami memiliki [style guide](http://google.github.io/styleguide/) untuk semua bahasa utama kami, bahkan untuk sebagian besar bahasa yang lebih jarang digunakan. Pastikan CL mengikuti style guide yang sesuai.

Jika ingin memperbaiki aspek style yang tidak tercantum dalam style guide, awali komentar dengan "Nit:" agar developer tahu bahwa itu detail kecil yang menurut Anda akan memperbaiki kode, tetapi tidak wajib. Jangan menghalangi masuknya CL hanya berdasarkan preferensi style pribadi.

Penulis CL sebaiknya tidak menggabungkan perubahan style besar dengan perubahan lain. Ini menyulitkan orang melihat apa yang berubah dalam CL, mempersulit merge dan rollback, serta menimbulkan masalah lain. Misalnya, jika penulis ingin memformat ulang seluruh berkas, minta mereka mengirim hanya perubahan format sebagai satu CL, lalu mengirim CL lain yang berisi perubahan fungsional setelahnya.

<a id="consistency"></a>

## Konsistensi

Bagaimana jika kode yang ada tidak konsisten dengan style guide? Berdasarkan [prinsip code review](standard.md#principles) kami, style guide merupakan acuan mutlak: jika sesuatu diwajibkan oleh style guide, CL sebaiknya mengikuti ketentuan itu.

Dalam beberapa kasus, style guide memberikan rekomendasi, bukan persyaratan. Dalam keadaan ini, perlu pertimbangan apakah kode baru sebaiknya mengikuti rekomendasi atau kode di sekitarnya. Utamakan mengikuti style guide, kecuali ketidakkonsistenan setempat akan terlalu membingungkan.

Jika tidak ada aturan lain yang berlaku, penulis sebaiknya menjaga konsistensi dengan kode yang ada.

Apa pun pilihannya, dorong penulis membuat laporan bug dan menambahkan TODO untuk merapikan kode yang sudah ada.

<a id="documentation"></a>

## Dokumentasi

Jika CL mengubah cara pengguna melakukan build, menjalankan test, berinteraksi dengan kode, atau merilisnya, pastikan dokumentasi terkait juga diperbarui, termasuk README, halaman g3doc, dan dokumentasi referensi yang dihasilkan secara otomatis. Jika CL menghapus atau menandai kode sebagai deprecated, pertimbangkan apakah dokumentasinya juga sebaiknya dihapus. Jika dokumentasi belum ada, mintalah.

## Setiap Baris {#every-line}

Secara umum, periksa *setiap* baris kode yang ditugaskan kepada Anda untuk ditinjau. Beberapa hal, seperti berkas data, kode yang dihasilkan otomatis, atau struktur data besar, terkadang dapat dipindai sekilas. Namun, jangan hanya memindai class, fungsi, atau blok kode yang ditulis manusia lalu menganggap isinya sudah benar. Tentu saja, sebagian kode memerlukan pemeriksaan lebih teliti daripada bagian lain&mdash;Anda harus mempertimbangkannya sendiri&mdash;tetapi setidaknya pastikan Anda *memahami* apa yang dilakukan seluruh kode.

Jika kode terlalu sulit dibaca dan hal ini memperlambat review, beri tahu developer dan tunggu mereka memperjelasnya sebelum Anda mencoba meninjau. Di Google, kami merekrut software engineer yang hebat, dan Anda salah satunya. Jika Anda tidak memahami kodenya, kemungkinan besar developer lain juga tidak. Karena itu, meminta developer memperjelas kode juga membantu developer di masa depan memahaminya.

Jika Anda memahami kode tetapi merasa tidak kompeten untuk meninjau bagian tertentu, [pastikan ada reviewer](#every-line-exceptions) yang kompeten pada CL tersebut, terutama untuk persoalan kompleks seperti privacy, security, concurrency, accessibility, internationalization, dan sebagainya.

### Pengecualian {#every-line-exceptions}

Bagaimana jika meninjau setiap baris memang tidak masuk akal? Misalnya, Anda adalah salah satu dari beberapa reviewer pada CL dan hanya diminta:

* Meninjau berkas tertentu yang merupakan bagian dari perubahan lebih besar.
* Meninjau aspek tertentu, seperti desain tingkat tinggi atau dampak terhadap privacy dan security.

Dalam keadaan ini, tuliskan bagian yang Anda tinjau dalam komentar. Utamakan memberikan [LGTM dengan komentar](speed.md#lgtm-with-comments).

Jika Anda memilih memberi LGTM setelah memastikan reviewer lain sudah meninjau bagian lainnya, nyatakan hal itu secara eksplisit dalam komentar agar ekspektasi jelas. Usahakan [merespons dengan cepat](speed.md#responses) setelah CL mencapai kondisi yang diharapkan.

<a id="context"></a>

## Konteks

Melihat CL dalam konteks yang lebih luas sering membantu. Biasanya, tool code review hanya menampilkan beberapa baris di sekitar bagian yang berubah. Terkadang, Anda perlu melihat seluruh berkas untuk memastikan perubahannya benar-benar masuk akal. Misalnya, Anda mungkin hanya melihat empat baris baru. Namun, ketika melihat seluruh berkas, ternyata keempat baris itu berada dalam method sepanjang 50 baris yang sekarang benar-benar perlu dipecah menjadi beberapa method kecil.

Memikirkan CL dalam konteks sistem secara keseluruhan juga bermanfaat. Apakah CL memperbaiki code health sistem atau justru membuat seluruh sistem lebih kompleks, kurang teruji, dan sebagainya? **Jangan menerima CL yang menurunkan code health sistem.** Sebagian besar sistem menjadi kompleks melalui akumulasi banyak perubahan kecil. Karena itu, penambahan kompleksitas sekecil apa pun dalam perubahan baru perlu dicegah.

## Hal yang Baik {#good-things}

Jika melihat hal yang baik dalam CL, beri tahu developer, terutama ketika mereka menanggapi komentar Anda dengan sangat baik. Code review sering hanya berfokus pada kesalahan, padahal sebaiknya juga memberi dorongan dan apresiasi atas praktik yang baik. Dalam mentoring, terkadang memberi tahu developer apa yang sudah dilakukan dengan benar bahkan lebih berharga daripada memberi tahu kesalahannya.

<a id="summary"></a>

## Ringkasan

Dalam code review, Anda sebaiknya memastikan bahwa:

- Kode dirancang dengan baik.
- Fungsionalitasnya baik bagi pengguna kode.
- Perubahan UI masuk akal dan tampilannya baik.
- Parallel programming dilakukan dengan aman.
- Kode tidak lebih kompleks daripada yang diperlukan.
- Developer tidak mengimplementasikan hal yang *mungkin* dibutuhkan nanti tetapi belum diketahui kebutuhannya sekarang.
- Kode memiliki unit test yang sesuai.
- Test dirancang dengan baik.
- Developer menggunakan nama yang jelas untuk semuanya.
- Komentar jelas, berguna, dan umumnya menjelaskan *mengapa*, bukan *apa*.
- Kode didokumentasikan dengan semestinya, umumnya dalam g3doc.
- Kode mengikuti style guide kami.

Pastikan Anda meninjau **setiap baris** kode yang ditugaskan, memperhatikan **konteks**, memastikan **code health meningkat**, dan memuji developer atas **hal baik** yang mereka lakukan.

Berikutnya: [Menelusuri CL Saat Review](navigate.md)
