// Tunggu sampai semua HTML dimuat
document.addEventListener("DOMContentLoaded", function() {

    // Ambil semua elemen yang kita perlukan
    const btnPage1 = document.getElementById('btn-page1');
    const btnPage2 = document.getElementById('btn-page2');
    
    const page1 = document.getElementById('page1');
    const page2 = document.getElementById('page2');

    // Apa yang terjadi saat tombol Halaman 1 diklik
    btnPage1.addEventListener('click', function() {
        // Tampilkan Halaman 1, Sembunyikan Halaman 2
        page1.classList.add('active');
        page2.classList.remove('active');

        // Atur status aktif di tombol
        btnPage1.classList.add('active');
        btnPage2.classList.remove('active');
    });

    // Apa yang terjadi saat tombol Halaman 2 diklik
    btnPage2.addEventListener('click', function() {
        // Tampilkan Halaman 2, Sembunyikan Halaman 1
        page2.classList.add('active');
        page1.classList.remove('active');

        // Atur status aktif di tombol
        btnPage2.classList.add('active');
        btnPage1.classList.remove('active');
    });

});