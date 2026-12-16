/* Progressive enhancement only: page content, links and review markers are static.
   There are intentionally no fetches, integrations, cookies or stored form data. */
'use strict';

document.documentElement.classList.add('js');

// Sections start hidden in HTML so disabled JavaScript never exposes them.
// Remove disabled sections and matching optional navigation links entirely.
const siteConfig = window.SITE_CONFIG || {};

function applyOrgConfig() {
  const legalName = siteConfig.legalName;
  const mission = siteConfig.missionStatement;
  const email = siteConfig.contactEmail;
  const year = siteConfig.copyrightYear || new Date().getFullYear();

  if (legalName) {
    document.querySelectorAll('[data-site-legal-name]').forEach((node) => {
      node.textContent = legalName;
    });
    document.querySelectorAll('#info-legal-name p').forEach((node) => {
      node.textContent = legalName;
    });
  }

  if (mission) {
    document.querySelectorAll('[data-site-mission]').forEach((node) => {
      node.textContent = mission;
    });
    document.querySelectorAll('#info-mission p').forEach((node) => {
      node.textContent = mission;
    });
  }

  if (email) {
    document.querySelectorAll('[data-site-contact-email]').forEach((node) => {
      node.textContent = email;
      if (node.tagName === 'A') node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('#info-public-contact a[href^="mailto:"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('#info-contact-email a[href^="mailto:"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
    document.querySelectorAll('a[href^="mailto:comfortmeasures24@gmail.com"]').forEach((node) => {
      node.textContent = email;
      node.setAttribute('href', `mailto:${email}`);
    });
  }

  const copyrightText = legalName ? `© ${year} ${legalName}` : '';
  document.querySelectorAll('[data-site-copyright]').forEach((node) => {
    node.textContent = copyrightText;
  });
  document.querySelectorAll('.footer-bottom').forEach((bottom) => {
    let line = bottom.querySelector('[data-site-copyright]');
    if (!line && copyrightText) {
      line = document.createElement('p');
      line.dataset.siteCopyright = '';
      bottom.insertBefore(line, bottom.firstChild);
    }
    if (line && copyrightText) line.textContent = copyrightText;
  });
}

applyOrgConfig();

function applySectionFlag(selector, enabled) {
  document.querySelectorAll(selector).forEach((element) => {
    if (enabled) element.hidden = false;
    else element.remove();
  });
}
applySectionFlag('[data-fl-disclosure], [data-fl-disclosure-nav]', siteConfig.showFLDisclosure === true);

const banner = document.querySelector('[data-staging-banner]');
const dismissButton = document.querySelector('[data-dismiss-banner]');
if (banner && dismissButton) {
  dismissButton.addEventListener('click', () => {
    // Dismiss this page's banner only; the yellow review markers always remain.
    banner.hidden = true;
    document.querySelector('.brand').focus();
  });
}

const menuButton = document.querySelector('[data-menu-toggle]');
const menu = document.querySelector('#primary-navigation');
if (menuButton && menu) {
  function setMenu(open) {
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.textContent = open ? 'Close menu' : 'Menu';
    menu.classList.toggle('is-open', open);
  }
  menuButton.addEventListener('click', () => {
    setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
  });
  menu.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      setMenu(false);
      menuButton.focus();
    }
  });
}

// Preview forms accept sample input solely to demonstrate the on-page state.
// Inputs deliberately have no name attribute or action destination. The static
// fieldset is disabled until this handler is installed, preventing fallback sends.
document.querySelectorAll('[data-preview-form]').forEach((form) => {
  const fields = form.querySelector('[data-demo-fields]');
  const confirmation = document.getElementById(form.dataset.confirmation);
  if (!fields || !confirmation) return;

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    form.reset();
    form.hidden = true;
    confirmation.hidden = false;
    confirmation.focus();
  });
  const resetButton = confirmation.querySelector('[data-reset-preview]');
  resetButton.addEventListener('click', () => {
    confirmation.hidden = true;
    form.hidden = false;
    form.querySelector('input, select, textarea').focus();
  });
  fields.disabled = false;
});

// Filter the local content inventory; there are no remote searches or embeds.
const library = document.querySelector('[data-content-library]');
if (library) {
  let category = 'all';
  const search = document.getElementById('content-search');
  const buttons = document.querySelectorAll('[data-content-filter]');
  const sections = library.querySelectorAll('[data-library-section]');
  const status = document.getElementById('content-status');

  function filterContent() {
    const query = search.value.trim().toLowerCase();
    let count = 0;
    sections.forEach((section) => {
      let visible = 0;
      section.querySelectorAll('[data-library-item]').forEach((item) => {
        const matchesCategory = category === 'all' || item.dataset.category.split(' ').includes(category);
        const matchesQuery = item.textContent.toLowerCase().includes(query);
        item.hidden = !(matchesCategory && matchesQuery);
        if (!item.hidden) visible += 1;
      });
      section.hidden = visible === 0;
      count += visible;
    });
    status.textContent = count ? `${count} items shown. Highlighted details still need confirmation.` : 'No items match. Try another search or choose All.';
  }
  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      category = button.dataset.contentFilter;
      buttons.forEach((other) => other.setAttribute('aria-pressed', String(other === button)));
      filterContent();
    });
  });
  search.addEventListener('input', filterContent);
  filterContent();
}

const eventFilters = document.querySelectorAll('[data-events-filter]');
if (eventFilters.length) {
  eventFilters.forEach((button) => {
    button.addEventListener('click', () => {
      const selected = button.dataset.eventsFilter;
      document.querySelectorAll('[data-event-group]').forEach((group) => {
        group.hidden = selected !== 'all' && group.dataset.eventGroup !== selected;
      });
      eventFilters.forEach((other) => other.setAttribute('aria-pressed', String(other === button)));
      document.getElementById('events-status').textContent = selected === 'all' ? 'Showing upcoming and past events.' : `Showing ${selected} events.`;
    });
  });
}

document.querySelectorAll('[data-slideshow]').forEach((root) => {
  const slides = [...root.querySelectorAll('[data-slide]')];
  if (!slides.length) return;
  const prev = root.querySelector('[data-slideshow-prev]');
  const next = root.querySelector('[data-slideshow-next]');
  const pause = root.querySelector('[data-slideshow-pause]');
  const status = root.querySelector('[data-slideshow-status]');
  let index = slides.findIndex((slide) => !slide.hidden);
  if (index < 0) index = 0;
  let timer = null;
  let paused = false;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function show(i) {
    index = (i + slides.length) % slides.length;
    slides.forEach((slide, n) => {
      const active = n === index;
      slide.hidden = !active;
      slide.classList.toggle('is-active', active);
    });
    if (status) status.textContent = `Slide ${index + 1} of ${slides.length}`;
  }

  function stopTimer() {
    if (timer) window.clearInterval(timer);
    timer = null;
  }

  function startTimer() {
    stopTimer();
    if (paused || reducedMotion || slides.length < 2) return;
    timer = window.setInterval(() => show(index + 1), 6000);
  }

  prev?.addEventListener('click', () => {
    show(index - 1);
    startTimer();
  });
  next?.addEventListener('click', () => {
    show(index + 1);
    startTimer();
  });
  pause?.addEventListener('click', () => {
    paused = !paused;
    pause.setAttribute('aria-pressed', String(paused));
    pause.textContent = paused ? 'Play' : 'Pause';
    if (paused) stopTimer();
    else startTimer();
  });

  show(index);
  if (reducedMotion) {
    pause?.setAttribute('hidden', '');
  } else {
    startTimer();
  }
});
