const menuToggle = document.getElementById('menuToggle');
const navMenu = document.getElementById('navMenu');

if (menuToggle && navMenu) {
  menuToggle.addEventListener('click', () => {
    const isOpen = navMenu.classList.toggle('open');
    menuToggle.setAttribute('aria-expanded', String(isOpen));
    menuToggle.textContent = isOpen ? '×' : '☰';
  });

  navMenu.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => {
      navMenu.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
      menuToggle.textContent = '☰';
    });
  });
}

// Reveal content gently as it enters the viewport. The page remains readable
// without JavaScript, and reduced-motion preferences are respected.
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!reduceMotion && 'IntersectionObserver' in window) {
  document.documentElement.classList.add('js-motion');

  const revealTargets = [
    '.section-label', '.section-heading', '.intro-photo', '.intro-content',
    '.principles > div', '.skill-card', '.project-card', '.mini-project-card',
    '.education-item', '.languages', '.contact-panel'
  ].flatMap((selector) => Array.from(document.querySelectorAll(selector)));

  revealTargets.forEach((element, index) => {
    element.classList.add('reveal');
    if (element.matches('.intro-photo, .project-art')) element.classList.add('reveal-left');
    if (element.matches('.intro-content, .project-details')) element.classList.add('reveal-right');
    if (element.matches('.principles > div, .skill-card, .education-item')) {
      element.classList.add('stagger-item');
      element.style.setProperty('--stagger-delay', `${(index % 4) * 85}ms`);
    }
  });

  const observer = new IntersectionObserver((entries, currentObserver) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        currentObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -35px 0px' });

  revealTargets.forEach((element) => observer.observe(element));
}