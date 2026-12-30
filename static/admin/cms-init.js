/*
 * Decap CMS settings of the QDT County editor.
 * 1. The demonstration back end "qdt-test-repo": the Decap test back end, with a
 *    correction. For an entry in its own folder (for example
 *    content/meetings/<date>/index.md), the test back end lists index.md as a
 *    media file, and the entry does not open. The correction lists only real
 *    media files. The content stays in the browser, as in the test back end.
 * 2. The site styles in the preview.
 */
(function () {
  'use strict';
  var CMS = window.CMS;
  if (!CMS) { return; }
  var base = CMS.getBackend('test-repo');
  if (base) {
    var QdtTestRepo = function (config, options) {
      var backend = base.init(config, options);
      backend.getMedia = function (folder) {
        var start = folder || backend.mediaFolder || '';
        var assets = [];
        var walk = function (node, path) {
          Object.keys(node || {}).forEach(function (key) {
            if (path === '' && key.indexOf('/') !== -1) { return; } // the folder keys of collections repeat the same files
            var value = node[key];
            var p = path ? path + '/' + key : key;
            if (value && typeof value === 'object' && Object.prototype.hasOwnProperty.call(value, 'content')) {
              var c = value.content;
              if (p.indexOf(start) === 0 && c && typeof c === 'object' && c.fileObj) { assets.push(backend.normalizeAsset(c)); }
            } else if (value && typeof value === 'object') {
              walk(value, p);
            }
          });
        };
        walk(window.repoFiles, '');
        return Promise.resolve(assets);
      };
      return backend;
    };
    CMS.registerBackend('qdt-test-repo', QdtTestRepo);
  }
  CMS.registerPreviewStyle('preview.css');
  CMS.init();
})();
