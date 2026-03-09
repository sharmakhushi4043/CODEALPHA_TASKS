const images = document.querySelectorAll(".image");
const lightbox = document.getElementById("lightbox");
const lightboxImg = document.getElementById("lightbox-img");

images.forEach(img => {
  img.onclick = () => {
    lightbox.style.display = "block";
    lightboxImg.src = img.src;
  };
});

function closeLightbox() {
  lightbox.style.display = "none";
}

function filterImages(category) {
  images.forEach(img => {
    img.style.display =
      category === "all" || img.classList.contains(category)
      ? "block" : "none";
  });
}