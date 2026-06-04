// Beauty Journal - Main JS

document.addEventListener('DOMContentLoaded', function () {

  // ====== SIDEBAR TOGGLE (mobile) ======
  const sidebar = document.getElementById('sidebar');
  const overlay = document.getElementById('sidebarOverlay');
  const menuBtn = document.getElementById('menuToggle');

  if (menuBtn && sidebar && overlay) {
    menuBtn.addEventListener('click', function () {
      sidebar.classList.toggle('show');
      overlay.classList.toggle('show');
    });

    overlay.addEventListener('click', function () {
      sidebar.classList.remove('show');
      overlay.classList.remove('show');
    });
  }

  // ====== ACTIVE NAV LINK ======
  const currentPath = window.location.pathname;
  document.querySelectorAll('.sidebar-nav .nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href && currentPath.startsWith(href) && href !== '/') {
      link.classList.add('active');
    } else if (href === '/' && (currentPath === '/' || currentPath === '/dashboard')) {
      link.classList.add('active');
    }
  });

  // ====== RANGE INPUT DISPLAY ======
  document.querySelectorAll('input[type="range"]').forEach(function (range) {
    const display = document.getElementById(range.id + '_display');
    if (display) {
      display.textContent = range.value;
      range.addEventListener('input', function () {
        display.textContent = this.value;
      });
    }
  });

  // ====== AUTO DISMISS ALERTS ======
  setTimeout(function () {
    document.querySelectorAll('.alert-dismissible').forEach(function (alert) {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert.close();
    });
  }, 4500);

  // ====== CONFIRM DELETE ======
  document.querySelectorAll('.btn-delete-confirm').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      const msg = this.dataset.confirm || 'Yakin mau hapus data ini?';
      if (!confirm(msg)) {
        e.preventDefault();
        e.stopPropagation();
      }
    });
  });

  // ====== ANIMATE STAT NUMBERS ======
  document.querySelectorAll('.stat-number[data-target]').forEach(function (el) {
    const target = parseInt(el.dataset.target, 10);
    if (isNaN(target)) return;
    let current = 0;
    const step = Math.max(1, Math.ceil(target / 30));
    const timer = setInterval(function () {
      current = Math.min(current + step, target);
      el.textContent = current;
      if (current >= target) clearInterval(timer);
    }, 30);
  });

  // ====== LEVEL BAR ANIMATION ======
  document.querySelectorAll('.level-bar-fill').forEach(function (bar) {
    const width = bar.dataset.width || '0';
    bar.style.width = '0%';
    setTimeout(function () {
      bar.style.width = width + '%';
    }, 200);
  });

});
