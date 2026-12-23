document.addEventListener('DOMContentLoaded', () => {
    const slides = document.querySelectorAll('.slide');
    let currentSlide = 0;

    function showSlide(n) {
        slides.forEach((slide, index) => {
            slide.classList.toggle('hidden', index !== n);
        });
        currentSlide = n;
    }

    if (slides.length > 0) {
        showSlide(0);

        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ') {
                if (currentSlide < slides.length - 1) showSlide(currentSlide + 1);
            } else if (e.key === 'ArrowLeft') {
                if (currentSlide > 0) showSlide(currentSlide - 1);
            }
        });
    }
});
