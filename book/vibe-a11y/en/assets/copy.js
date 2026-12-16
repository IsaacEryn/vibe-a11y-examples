/* Copy button.
 *
 * Shows the copy result on screen and inserts it into a role="status" region.
 * The key point is to convey the result with text, not color or an icon alone.
 */
(function () {
  var status = document.getElementById('copy-status');

  function announce(message) {
    if (!status) return;
    status.textContent = '';
    // Clear the text first so copying the same text twice is announced again.
    window.setTimeout(function () { status.textContent = message; }, 60);
    window.clearTimeout(announce.timer);
    announce.timer = window.setTimeout(function () { status.textContent = ''; }, 6000);
  }

  document.addEventListener('click', function (event) {
    var button = event.target.closest('[data-copy]');
    if (!button) return;

    var source = document.getElementById(button.getAttribute('data-copy'));
    if (!source) return;

    var heading = button.closest('.snippet').querySelector('h2, h3');
    var label = heading ? heading.textContent.trim() : 'Content';

    navigator.clipboard.writeText(source.textContent).then(function () {
      announce(label + ' copied');
    }, function () {
      announce('Could not copy. Please select and copy the text below manually.');
    });
  });
})();
