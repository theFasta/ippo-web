// Anonymous visit counter: page, language and event, nothing about the
// visitor. No cookies, no identifiers, no libraries.
// The receiving script is tool/sheet/apps_script.gs in the app repo.
(function () {
  'use strict';
  var COUNTER = 'https://script.google.com/macros/s/AKfycbw_-2GrGixYIw5OsJEgEbPusq0f7llsU2wHCq6FlZ4AZVF1Fo6Rn2BlA4T4YXNoEBxIPw/exec'; // Apps Script web app URL
  if (!COUNTER || location.hostname !== 'learnippo.com') return;

  var path = location.pathname;
  var page = path.indexOf('hiragana') !== -1 ? 'hiragana'
      : path.indexOf('katakana') !== -1 ? 'katakana' : 'home';

  function hit(event) {
    try {
      fetch(COUNTER + '?what=hit&p=' + page + '&l=' + document.documentElement.lang + '&e=' + event,
          {mode: 'no-cors', keepalive: true, credentials: 'omit'});
    } catch (err) { /* old browser: no count */ }
  }

  hit('view');
  window.addEventListener('beforeprint', function () { hit('print'); });
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a');
    if (a && a.href.indexOf('play.google.com') !== -1) hit('store');
  });
})();
