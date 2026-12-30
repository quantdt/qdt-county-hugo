/*
 * Undo a change (QDT County editor).
 *
 * Demonstration (test back end): a sample history (../undo-history.json). A
 * restore changes nothing on a server, and the page says so.
 *
 * County site (GitHub back end): the page reads the commits of the content
 * folder with the GitHub API, with the token of the editor sign-in (Decap CMS
 * keeps it in localStorage as "decap-cms-user"). A restore writes the earlier
 * version of the file as a new commit. The release checks then run again.
 */
(function () {
  'use strict';
  var rows = document.getElementById('undo-rows');
  var statusBox = document.getElementById('undo-status');
  var modeBox = document.getElementById('undo-mode');

  function say(text) { statusBox.textContent = text; }
  function cell(tr, text) { var td = document.createElement('td'); td.textContent = text; tr.appendChild(td); return td; }
  function when(iso) {
    var d = new Date(iso);
    return isNaN(d) ? iso : d.toLocaleString('en-US', { dateStyle: 'long', timeStyle: 'short' });
  }
  function titleOf(text, fallback) {
    var m = /^title:\s*"?(.*?)"?\s*$/m.exec(text || '');
    return m ? m[1] : fallback;
  }
  function render(list, restore) {
    rows.textContent = '';
    if (!list.length) {
      var tr0 = document.createElement('tr');
      cell(tr0, 'No changes found.').colSpan = 5;
      rows.appendChild(tr0);
      return;
    }
    list.forEach(function (item) {
      var tr = document.createElement('tr');
      cell(tr, when(item.when));
      cell(tr, item.who);
      cell(tr, item.title);
      cell(tr, item.change);
      var td = cell(tr, '');
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = 'Restore the earlier version';
      b.setAttribute('aria-label', 'Restore the earlier version of ' + item.title);
      b.addEventListener('click', function () {
        if (!window.confirm('Restore the earlier version of "' + item.title + '"?')) { return; }
        b.disabled = true;
        restore(item).then(function (msg) { say(msg); b.textContent = 'Restored'; })
          .catch(function (e) { say('The restore did not complete: ' + e.message); b.disabled = false; });
      });
      td.appendChild(b);
      rows.appendChild(tr);
    });
  }

  /* ---------------------------------------------------------- demonstration */
  function demo() {
    modeBox.textContent = 'Demonstration: this is a sample history. A restore changes nothing on a server.';
    return fetch('../undo-history.json').then(function (r) { return r.json(); }).then(function (list) {
      render(list, function (item) {
        var what = item.change === 'Deleted' ? 'The deleted item is back' : 'The earlier text is back';
        return Promise.resolve(what + ': "' + item.title + '". In a county site, this is a new change in the history, and the site changes after the checks pass.');
      });
    });
  }

  /* ---------------------------------------------------------- GitHub back end */
  function github(cfg) {
    var user = null;
    try { user = JSON.parse(window.localStorage.getItem('decap-cms-user') || 'null'); } catch (e) { user = null; }
    if (!user || !user.token) {
      modeBox.textContent = 'Open the editor and sign in first. Then come to this page again.';
      rows.textContent = '';
      return Promise.resolve();
    }
    var api = 'https://api.github.com/repos/' + cfg.repo;
    var headers = { Authorization: 'Bearer ' + user.token, Accept: 'application/vnd.github+json' };
    function get(url) {
      return fetch(url, { headers: headers }).then(function (r) {
        if (!r.ok) { throw new Error('GitHub answered ' + r.status); }
        return r.json();
      });
    }
    function b64(text) { return btoa(unescape(encodeURIComponent(text))); }
    function unb64(data) { return decodeURIComponent(escape(atob(data.replace(/\n/g, '')))); }
    modeBox.textContent = 'County repository: ' + cfg.repo + ', branch ' + cfg.branch + '.';
    return get(api + '/commits?path=content&sha=' + encodeURIComponent(cfg.branch) + '&per_page=15').then(function (commits) {
      return Promise.all(commits.map(function (c) { return get(api + '/commits/' + c.sha); }));
    }).then(function (details) {
      var list = [];
      details.forEach(function (c) {
        (c.files || []).filter(function (f) { return f.filename.indexOf('content/') === 0; }).forEach(function (f) {
          list.push({
            when: c.commit.author.date, who: c.commit.author.name, file: f.filename,
            title: f.filename.replace(/^content\//, ''), change: f.status === 'removed' ? 'Deleted' : (f.status === 'added' ? 'Added' : 'Edited'),
            parent: c.parents.length ? c.parents[0].sha : null
          });
        });
      });
      render(list, function (item) {
        if (!item.parent) { return Promise.reject(new Error('This change has no earlier version.')); }
        var path = item.file.split('/').map(encodeURIComponent).join('/');
        return get(api + '/contents/' + path + '?ref=' + item.parent).then(function (old) {
          var text = unb64(old.content);
          return fetch(api + '/contents/' + path + '?ref=' + encodeURIComponent(cfg.branch), { headers: headers })
            .then(function (r) { return r.ok ? r.json() : null; })
            .then(function (current) {
              var body = { message: 'Undo: restore the earlier version of ' + item.file, content: b64(text), branch: cfg.branch };
              if (current && current.sha) { body.sha = current.sha; }
              return fetch(api + '/contents/' + path, { method: 'PUT', headers: headers, body: JSON.stringify(body) });
            }).then(function (r) {
              if (!r.ok) { throw new Error('GitHub answered ' + r.status); }
              return 'Restored: "' + titleOf(text, item.title) + '". The site changes after the checks pass.';
            });
        });
      });
    });
  }

  /* The editor settings tell which back end the editor uses. */
  fetch('../config.yml').then(function (r) { return r.text(); }).then(function (yml) {
    var name = (/^\s*name:\s*(\S+)/m.exec(yml.split('collections:')[0]) || [])[1];
    if (name === 'github') {
      var repo = (/^\s*repo:\s*(\S+)/m.exec(yml) || [])[1];
      var branch = (/^\s*branch:\s*(\S+)/m.exec(yml) || [])[1] || 'main';
      return github({ repo: repo, branch: branch });
    }
    return demo();
  }).catch(function (e) {
    rows.textContent = '';
    say('The history is not available: ' + e.message);
  });
})();
