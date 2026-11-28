/* Progressive enhancement only: page content, links and review markers are static.
   There are intentionally no fetches, integrations, cookies or stored form data. */
'use strict';

document.documentElement.classList.add('js');

// Sections start hidden in HTML so disabled JavaScript never exposes them.
// Remove disabled sections and matching optional navigation links entirely.
const siteConfig = window.SITE_CONFIG || {};
function applySectionFlag(selector, enabled) {
  document.querySelectorAll(selector).forEach((element) => {
    if (enabled) element.hidden = false;
    else element.remove();
  });
}
applySectionFlag('[data-board-section], [data-board-nav]', siteConfig.showBoard === true);
applySectionFlag('[data-fl-disclosure], [data-fl-disclosure-nav]', siteConfig.showFLDisclosure === true);

// A future donation link requires both an explicit switch and an HTTPS URL.
// The Donate information page and its primary navigation remain available.
const donateUrl = typeof siteConfig.donateUrl === 'string' ? siteConfig.donateUrl.trim() : '';
let donateEnabled = false;
try {
  donateEnabled = siteConfig.showDonate === true && new URL(donateUrl).protocol === 'https:';
} catch {
  // Empty or malformed configuration keeps the payment scaffold inactive.
}
document.querySelectorAll('[data-donate-cta]').forEach((link) => {
  if (!donateEnabled) {
    link.remove();
    return;
  }
  link.setAttribute('href', donateUrl);
  link.hidden = false;
});
if (donateEnabled) {
  document.querySelectorAll('[data-donate-unavailable]').forEach((message) => message.remove());
}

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
      document.getElementById('events-status').textContent = selected === 'all' ? 'Showing upcoming event review slots and historical references.' : `Showing ${selected} event listings and review slots.`;
    });
  });
}
