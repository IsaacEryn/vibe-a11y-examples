/* Theme mode (light/dark) selector.
 *
 * Defaults to the system setting. When a user chooses a mode, it is saved
 * so the same mode applies on future visits. The saved value is set as the
 * data-theme attribute on <html>, and site.css updates colors based on it.
 *
 * Load this file in <head> without defer to avoid a brief flash of the
 * wrong color theme on initial load.
 */
(function () {
  var KEY = 'vibe-a11y-theme';
  var MODES = [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']];
  var root = document.documentElement;

  // Storage access can be blocked in Safari Private Browsing or when opened via file://.
  function read() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function write(value) {
    try {
      if (value === 'system') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, value);
    } catch (e) { /* Persistence fails silently; the selection still works for this visit. */ }
  }

  function apply(mode) {
    if (mode === 'light' || mode === 'dark') root.setAttribute('data-theme', mode);
    else root.removeAttribute('data-theme');  // Without the attribute, the page follows the system setting.
  }

  apply(read());

  document.addEventListener('DOMContentLoaded', function () {
    var nav = document.querySelector('.topnav');
    if (!nav) return;

    var label = document.createElement('label');
    label.htmlFor = 'theme-select';
    label.textContent = 'Theme';

    var select = document.createElement('select');
    select.id = 'theme-select';
    MODES.forEach(function (mode) {
      select.appendChild(new Option(mode[1], mode[0]));
    });
    select.value = read() || 'system';
    select.addEventListener('change', function () {
      write(select.value);
      apply(select.value);
    });

    var wrap = document.createElement('span');
    wrap.className = 'theme-switch';
    wrap.append(label, select);
    nav.appendChild(wrap);
  });
})();
