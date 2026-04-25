(function () {
  const root = document.documentElement;
  const button = document.getElementById('themeToggle');
  const storageKey = 'django-blog-theme';

  const applyTheme = (theme) => {
    root.setAttribute('data-theme', theme);
    if (button) {
      const icon = button.querySelector('i');
      if (icon) {
        icon.className = theme === 'dark' ? 'bi bi-sun' : 'bi bi-moon-stars';
      }
    }
  };

  const savedTheme = localStorage.getItem(storageKey);
  if (savedTheme) {
    applyTheme(savedTheme);
  }

  if (button) {
    button.addEventListener('click', () => {
      const nextTheme = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      localStorage.setItem(storageKey, nextTheme);
      applyTheme(nextTheme);
    });
  }
})();
