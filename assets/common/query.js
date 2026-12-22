/* Zolo: keep only the site's own query parameters in the address. Loaded synchronously in <head>
 * on every page and redirect.
 *
 *   ours      utm_* on every page; id and deal on /place/ only
 *   removed   every other parameter, such as the fbclid that Facebook adds to links
 *
 * Its place in the page matters:
 *   - before the Google tag, which can count a later change of the address as a second page view;
 *   - after place.js on /place/, which decides on the link as it arrived;
 *   - before a redirect's own script, which passes on the address it finds.
 *
 * Names are compared decoded, as place.js reads them. What is kept stays byte for byte and in its
 * order: no value is ever decoded. The page is not reloaded and gets no new history entry.
 */
(function () {
  "use strict";

  var SHARE_PATH = "/place/";

  function isOurs(pair) {
    var eq = pair.indexOf("=");
    var name;
    try {
      name = decodeURIComponent((eq < 0 ? pair : pair.slice(0, eq)).replace(/\+/g, " "));
    } catch (e) {
      return false;   // a name with malformed %-encoding is not ours
    }
    if (name.indexOf("utm_") === 0) return true;
    return location.pathname === SHARE_PATH && (name === "id" || name === "deal");
  }

  try {
    // Cut the whole address, not location.pathname: a path that starts with "//" would read as another host.
    var href = location.href;
    var hashAt = href.indexOf("#");
    var fragment = hashAt < 0 ? "" : href.slice(hashAt);
    var address = hashAt < 0 ? href : href.slice(0, hashAt);
    var queryAt = address.indexOf("?");
    if (queryAt < 0) return;

    var pairs = address.slice(queryAt + 1).split("&");
    var kept = [];
    var removed = false;
    for (var i = 0; i < pairs.length; i++) {
      if (!pairs[i]) continue;
      if (isOurs(pairs[i])) kept.push(pairs[i]);
      else removed = true;
    }
    if (!removed) return;

    history.replaceState(history.state, "", address.slice(0, queryAt) + (kept.length ? "?" + kept.join("&") : "") + fragment);
  } catch (e) {}   // the address stays as it is
})();
