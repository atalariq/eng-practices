---
layout: indonesian
lang: id
title: "Kecepatan Code Review"
---

> **Terjemahan komunitas Indonesia** · [Sumber Inggris](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/speed.md) · [CC-BY-3.0](https://creativecommons.org/licenses/by/3.0/). Diterjemahkan dan diperiksa oleh AI; belum ditinjau manusia.

[Beranda Indonesia]({{ '/id/' | relative_url }}) · [Panduan Code Review]({{ '/id/review/' | relative_url }})

<a id="speed-of-code-reviews"></a>

# Kecepatan Code Review

## Mengapa Code Review Sebaiknya Cepat? {#why}

**Di Google, kami mengoptimalkan kecepatan tim developer menghasilkan produk bersama**, bukan kecepatan seorang developer menulis kode. Kecepatan pengembangan individu penting, tetapi tidak *sepenting* laju kemajuan seluruh tim.

Ketika code review lambat, beberapa hal terjadi:

* **Laju kemajuan tim secara keseluruhan menurun.** Memang, individu yang tidak segera menanggapi review dapat menyelesaikan pekerjaan lain. Namun, fitur baru dan perbaikan bug untuk anggota tim lainnya tertunda berhari-hari, berminggu-minggu, atau berbulan-bulan karena setiap CL menunggu review dan review ulang.
* **Developer mulai memprotes proses code review.** Jika reviewer hanya merespons setiap beberapa hari, tetapi setiap kali meminta perubahan besar pada CL, developer bisa frustrasi dan kesulitan. Ini sering diungkapkan sebagai keluhan bahwa reviewer terlalu “ketat”. Jika reviewer meminta perubahan besar yang *sama*, yang memang memperbaiki code health, tetapi merespons *dengan cepat* setiap kali developer memperbarui CL, keluhan cenderung menghilang. **Sebagian besar keluhan tentang proses code review sebenarnya dapat diatasi dengan mempercepat prosesnya.**
* **Code health dapat terdampak.** Review yang lambat meningkatkan tekanan untuk mengizinkan developer memasukkan CL yang kualitasnya belum sebaik yang seharusnya. Review lambat juga mengurangi dorongan untuk merapikan kode, melakukan refactoring, dan menyempurnakan CL yang ada.

## Seberapa Cepat Code Review Sebaiknya Dilakukan? {#fast}

Jika Anda tidak sedang mengerjakan tugas yang membutuhkan fokus, **sebaiknya lakukan code review tidak lama setelah permintaannya masuk.**

**Respons sebaiknya diberikan paling lambat dalam satu hari kerja** setelah permintaan code review masuk, yaitu sebagai pekerjaan pertama keesokan paginya.

Dengan mengikuti panduan ini, CL pada umumnya seharusnya dapat menjalani beberapa putaran review, jika diperlukan, dalam satu hari.

## Kecepatan dan Interupsi {#interruption}

Ada satu keadaan ketika kecepatan individu lebih diutamakan daripada kecepatan tim. **Jika Anda sedang fokus mengerjakan sesuatu, seperti menulis kode, jangan menginterupsi diri sendiri untuk melakukan code review.** Penelitian menunjukkan bahwa developer dapat memerlukan waktu lama untuk kembali ke alur pengembangan yang lancar setelah terinterupsi. Jadi, menginterupsi diri saat menulis kode sebenarnya *lebih* merugikan tim daripada membuat developer lain menunggu sebentar untuk code review.

Sebaliknya, tunggu titik jeda dalam pekerjaan sebelum merespons permintaan review. Misalnya, setelah tugas penulisan kode saat ini selesai, setelah makan siang, sepulang rapat, setelah kembali dari ruang istirahat, dan sebagainya.

## Respons Cepat {#responses}

Ketika membahas kecepatan code review, yang kami maksud adalah waktu *respons*, bukan lamanya CL menjalani seluruh review hingga dimasukkan. Idealnya, seluruh proses juga cepat. Namun, **kecepatan *setiap respons* bahkan lebih penting daripada kecepatan proses secara keseluruhan.**

Meskipun terkadang seluruh *proses* review membutuhkan waktu lama, respons reviewer yang cepat sepanjang proses sangat mengurangi frustrasi developer terhadap code review yang “lambat”.

Jika Anda terlalu sibuk untuk meninjau seluruh CL saat permintaan masuk, Anda tetap dapat mengirim respons singkat yang memberi tahu kapan Anda akan menanganinya, menyarankan reviewer lain yang mungkin dapat merespons lebih cepat, atau [memberikan komentar umum awal](navigate.md). Catatan: ini bukan berarti Anda sebaiknya menginterupsi penulisan kode bahkan sekadar untuk mengirim respons tersebut&mdash;kirimkan pada titik jeda yang wajar dalam pekerjaan.

**Reviewer perlu meluangkan cukup waktu agar yakin bahwa “LGTM” mereka berarti “kode ini memenuhi [standar kami](standard.md)”.** Namun, idealnya setiap respons tetap [cepat](#fast).

## Review Lintas Zona Waktu {#tz}

Saat menghadapi perbedaan zona waktu, usahakan membalas penulis ketika mereka masih sempat merespons sebelum jam kerjanya berakhir. Jika mereka sudah selesai bekerja hari itu, usahakan review selesai sebelum mereka mulai bekerja keesokan harinya.

## LGTM dengan Komentar {#lgtm-with-comments}

Untuk mempercepat code review, ada keadaan tertentu ketika reviewer sebaiknya memberi LGTM/Approval meskipun masih meninggalkan komentar yang belum ditangani pada CL. Ini sebaiknya dilakukan jika setidaknya salah satu kondisi berikut berlaku:

* Reviewer yakin developer akan menangani seluruh komentar yang tersisa dengan semestinya.
* Komentar tersebut tidak *harus* ditindaklanjuti oleh developer.
* Sarannya kecil, misalnya mengurutkan import, memperbaiki typo di sekitar perubahan, menerapkan perbaikan yang disarankan, menghapus dependency yang tidak digunakan, dan sebagainya.

Reviewer sebaiknya menjelaskan pilihan mana yang dimaksud jika belum jelas.

LGTM dengan Komentar sangat layak dipertimbangkan ketika developer dan reviewer berada di zona waktu berbeda. Tanpanya, developer mungkin harus menunggu sehari penuh hanya untuk mendapatkan “LGTM, Approval”.

## CL Besar {#large}

Jika seseorang mengirim CL yang begitu besar hingga Anda tidak tahu kapan sempat meninjaunya, respons yang umumnya tepat adalah meminta developer [memecah CL menjadi beberapa CL kecil](../developer/small-cls.md) yang saling melanjutkan, bukan satu CL besar yang harus ditinjau sekaligus. Biasanya ini memungkinkan dan sangat membantu reviewer, meskipun developer perlu melakukan pekerjaan tambahan.

Jika CL *tidak dapat* dipecah menjadi beberapa CL kecil dan Anda tidak punya waktu untuk segera meninjau seluruhnya, setidaknya tulis komentar tentang desain CL secara keseluruhan, lalu kembalikan kepada developer untuk diperbaiki. Salah satu tujuan reviewer sebaiknya selalu menghilangkan hambatan developer atau memungkinkan mereka segera mengambil langkah berikutnya, tanpa mengorbankan code health.

## Perbaikan Code Review dari Waktu ke Waktu {#time}

Jika Anda mengikuti panduan ini dan melakukan code review dengan ketat, proses code review secara keseluruhan seharusnya cenderung semakin cepat. Developer belajar apa yang dibutuhkan untuk kode yang sehat dan mengirim CL yang sudah bagus sejak awal, sehingga waktu review semakin singkat. Reviewer belajar merespons dengan cepat tanpa menambah latency yang tidak perlu dalam proses review. Namun, **jangan mengorbankan [standar code review](standard.md) atau kualitas demi peningkatan laju kemajuan yang hanya semu**&mdash;dalam jangka panjang, hal itu sebenarnya tidak mempercepat apa pun.

<a id="emergencies"></a>

## Keadaan Darurat

Ada pula [keadaan darurat](../emergencies.md) ketika CL harus menjalani *seluruh* proses review dengan sangat cepat dan panduan kualitas dilonggarkan. Namun, lihat [Apa yang Termasuk Keadaan Darurat?](../emergencies.md#what) untuk mengetahui situasi yang benar-benar termasuk keadaan darurat dan yang tidak.

Berikutnya: [Menulis Komentar Code Review](comments.md)
