---
layout: indonesian
lang: id
title: "Menghadapi Penolakan dalam Code Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/pushback.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="handling-pushback-in-code-reviews"></a>

# Menghadapi Penolakan dalam Code Review

Terkadang developer menolak masukan dalam code review. Mereka mungkin tidak setuju dengan saran Anda atau mengeluhkan bahwa Anda secara umum terlalu ketat.

## Siapa yang Benar? {#who_is_right}

Ketika developer tidak setuju dengan saran Anda, luangkan waktu untuk mempertimbangkan apakah mereka benar. Sering kali mereka lebih dekat dengan kode daripada Anda, sehingga memang mungkin lebih memahami aspek tertentu. Apakah argumen mereka masuk akal? Apakah argumen tersebut masuk akal dari sisi code health? Jika ya, katakan bahwa mereka benar dan jangan lanjutkan persoalan itu.

Namun, developer tidak selalu benar. Dalam keadaan ini, reviewer sebaiknya menjelaskan lebih lanjut mengapa sarannya dianggap tepat. Penjelasan yang baik menunjukkan pemahaman atas tanggapan developer sekaligus memberikan informasi tambahan tentang alasan perubahan diminta.

Khususnya, jika reviewer yakin sarannya memperbaiki code health, ia sebaiknya terus memperjuangkan perubahan itu apabila peningkatan kualitas kode yang dihasilkan sepadan dengan pekerjaan tambahan yang diminta. **Perbaikan code health cenderung berlangsung melalui langkah-langkah kecil.**

Terkadang, saran perlu dijelaskan beberapa kali sebelum benar-benar dipahami. Pastikan Anda selalu [sopan](comments.md#courtesy) dan menunjukkan bahwa Anda *mendengar* apa yang disampaikan developer, hanya saja Anda tidak *setuju*.

## Membuat Developer Kesal {#upsetting_developers}

Reviewer terkadang merasa developer akan kesal jika mereka bersikeras meminta perbaikan. Terkadang developer memang kesal, tetapi biasanya hanya sebentar. Kemudian, mereka justru sangat berterima kasih karena Anda membantu meningkatkan kualitas kode mereka. Biasanya, jika komentar Anda [sopan](comments.md#courtesy), developer sebenarnya tidak akan kesal; kekhawatiran itu hanya ada di pikiran reviewer. Rasa kesal biasanya lebih berkaitan dengan [cara komentar ditulis](comments.md#courtesy) daripada ketegasan reviewer dalam menjaga kualitas kode.

## Merapikannya Nanti {#later}

Salah satu sumber penolakan yang umum adalah keinginan developer untuk segera menyelesaikan pekerjaan, sesuatu yang dapat dipahami. Mereka tidak ingin menjalani satu putaran review lagi hanya untuk memasukkan CL. Karena itu, mereka mengatakan akan merapikannya dalam CL berikutnya dan meminta Anda memberi LGTM pada CL *ini* sekarang. Sebagian developer sangat disiplin dan langsung menulis CL lanjutan untuk memperbaiki masalahnya. Namun, pengalaman menunjukkan bahwa semakin lama waktu berlalu sejak CL awal ditulis, semakin kecil kemungkinan perapian tersebut dilakukan. Bahkan, biasanya jika perapian tidak dilakukan *segera* setelah CL saat ini, pekerjaan itu tidak pernah terjadi. Ini bukan karena developer tidak bertanggung jawab, melainkan karena mereka memiliki banyak pekerjaan, sehingga perapian tersisih atau terlupakan di tengah kesibukan. Karena itu, biasanya lebih baik meminta dengan tegas agar developer merapikan CL *sekarang*, sebelum kode masuk ke codebase dan dianggap “selesai”. Membiarkan orang “merapikannya nanti” merupakan salah satu cara umum codebase mengalami penurunan kualitas.

Jika CL menambahkan kompleksitas baru, kompleksitas tersebut harus dirapikan sebelum CL dimasukkan, kecuali dalam [keadaan darurat](../emergencies.md). Jika CL menyingkap masalah di sekitarnya yang belum dapat ditangani sekarang, developer sebaiknya membuat laporan bug untuk perapian tersebut dan menugaskannya kepada diri sendiri agar tidak terlupakan. Mereka juga boleh menambahkan komentar TODO pada kode yang merujuk laporan bug itu.

## Keluhan Umum tentang Ketatnya Review {#strictness}

Jika code review sebelumnya cukup longgar lalu menjadi ketat, sebagian developer akan mengeluh dengan keras. Meningkatkan [kecepatan](speed.md) code review biasanya membuat keluhan tersebut mereda.

Terkadang dibutuhkan waktu berbulan-bulan agar keluhan mereda. Namun, pada akhirnya developer cenderung melihat nilai code review yang ketat setelah melihat betapa baiknya kode yang dihasilkan. Terkadang penentang paling keras bahkan menjadi pendukung terkuat ketika suatu kejadian membuat mereka benar-benar memahami manfaat ketegasan Anda.

## Menyelesaikan Konflik {#conflicts}

Jika Anda sudah mengikuti semua hal di atas tetapi masih mengalami konflik dengan developer yang tidak dapat diselesaikan, lihat [Standar Code Review](standard.md) untuk panduan dan prinsip yang dapat membantu menyelesaikannya.
