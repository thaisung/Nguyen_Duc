/* Dùng chung cho mọi trang phía khách (không cần jQuery). Nhớ tăng ?v= trong partials/head_assets.html khi sửa. */
(function () {
  function formatNumber(num) {
    return String(num || '').trim().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  }

  function ready() {
    // Giá: 3550000 -> 3.550.000
    document.querySelectorAll('.format_number').forEach(function (el) {
      el.textContent = formatNumber(el.textContent);
    });

    // Slider chạy ngang: tải sẵn toàn bộ ảnh khi sắp cuộn tới, tránh khung trống lúc chuyển
    var strip = document.getElementById('midStripSlider');
    if (strip && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries, observer) {
        if (!entries.some(function (e) { return e.isIntersecting; })) return;
        strip.querySelectorAll('img').forEach(function (img) { img.loading = 'eager'; });
        observer.disconnect();
      }, { rootMargin: '800px' }).observe(strip);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready);
  else ready();

  // Thẻ sản phẩm: đổi size -> đổi giá
  document.addEventListener('change', function (e) {
    var select = e.target.closest('.product-card .product-select');
    if (!select) return;
    var option = select.options[select.selectedIndex];
    var display = select.closest('.product-card').querySelector('.price-display');
    if (option && display) display.textContent = formatNumber(option.dataset.price);
  });

  // Bấm vào thẻ sản phẩm / bài viết / tin tức -> sang trang chi tiết (trừ nút, link, ô chọn bên trong)
  document.addEventListener('click', function (e) {
    var card = e.target.closest('.product-card[data-href], .blog-card[data-href], .news-card[data-href]');
    if (!card || e.target.closest('a, select, option, button, .product-select-wrap')) return;
    window.location.href = card.dataset.href;
  });
})();
