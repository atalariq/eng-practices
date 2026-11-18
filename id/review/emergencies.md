---
layout: indonesian
lang: id
title: "Keadaan Darurat"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/emergencies.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="emergencies"></a>

# Keadaan Darurat

Terkadang, ada CL darurat yang harus melewati seluruh proses code review secepat mungkin.

## Apa yang Termasuk Keadaan Darurat? {#what}

CL darurat adalah perubahan **kecil** yang memungkinkan peluncuran besar dilanjutkan alih-alih melakukan rollback, memperbaiki bug yang berdampak besar pada pengguna di production, menangani persoalan hukum yang mendesak, menutup celah keamanan besar, dan sebagainya.

Dalam keadaan darurat, yang benar-benar kami utamakan adalah kecepatan seluruh proses code review, bukan hanya [kecepatan respons](reviewer/speed.md). *Hanya* dalam keadaan ini, reviewer sebaiknya lebih mengutamakan kecepatan review dan kebenaran kode—apakah kode benar-benar mengatasi keadaan darurat?—daripada hal lain. Selain itu, mungkin sudah jelas, review semacam ini sebaiknya didahulukan dari semua code review lain ketika muncul.

Namun, setelah keadaan darurat teratasi, Anda sebaiknya memeriksa kembali CL darurat tersebut dan memberikan [review yang lebih menyeluruh](reviewer/looking-for.md).

## Apa yang BUKAN Keadaan Darurat? {#not}

Untuk memperjelas, hal-hal berikut *bukan* keadaan darurat:

- Ingin melakukan peluncuran minggu ini alih-alih minggu depan, kecuali memang ada [hard deadline](#deadlines) untuk peluncuran, misalnya kesepakatan dengan mitra.
- Developer sudah mengerjakan fitur sangat lama dan benar-benar ingin CL-nya segera masuk.
- Semua reviewer berada di zona waktu lain yang sedang malam, atau sedang mengikuti kegiatan di luar kantor.
- Hari Jumat sudah hampir berakhir dan akan menyenangkan jika CL ini masuk sebelum developer berangkat menikmati akhir pekan.
- Manajer mengatakan review harus selesai dan CL harus dimasukkan hari ini karena [soft deadline, bukan hard deadline](#deadlines).
- Melakukan rollback CL yang menyebabkan test gagal atau build rusak.

Dan sebagainya.

## Apa Itu Hard Deadline? {#deadlines}

Hard deadline adalah tenggat yang jika terlewat akan menyebabkan **sesuatu yang sangat merugikan**. Contohnya:

- CL harus diserahkan sebelum tanggal tertentu untuk memenuhi kewajiban kontrak.
- Produk Anda akan gagal total di pasar jika tidak dirilis sebelum tanggal tertentu.
- Beberapa produsen hardware hanya mengirimkan hardware baru sekali setahun. Melewatkan tenggat penyerahan kode kepada mereka dapat berakibat sangat merugikan, tergantung jenis kode yang ingin Anda kirimkan.

Menunda rilis selama seminggu bukanlah bencana. Melewatkan konferensi penting mungkin berakibat sangat merugikan, tetapi sering kali tidak.

Sebagian besar tenggat adalah soft deadline, bukan hard deadline. Tenggat tersebut mencerminkan keinginan agar fitur selesai pada waktu tertentu. Tenggat ini penting, tetapi Anda sebaiknya tidak mengorbankan code health untuk memenuhinya.

Jika siklus rilis Anda panjang, beberapa minggu, Anda mungkin tergoda mengorbankan kualitas code review agar fitur bisa masuk sebelum siklus berikutnya. Namun, jika berulang, pola ini sering membuat proyek menumpuk technical debt yang sulit ditangani. Jika developer rutin menyerahkan CL menjelang akhir siklus yang “harus masuk” hanya dengan review sepintas, tim sebaiknya mengubah prosesnya agar perubahan fitur besar dilakukan pada awal siklus dan memiliki cukup waktu untuk review yang baik.
