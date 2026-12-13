// Fretline Drums - a second picker entry that always shows Fretline's drum view.
// No drum code of its own: it calls the factory the Fretline plugin defines, so
// both share one copy of the code and the same saved settings. (AGPL-3.0)
(function () {
    'use strict';
    function createFactory() {
        const drums = window.__FL && window.__FL.drums;   // looked up late: load order does not matter
        if (!drums) throw new Error('Fretline Drums needs the Fretline plugin');
        return drums();
    }
    createFactory.contextType = 'webgl2';
    // No matchesArrangement: picked by hand only, Auto stays with "Fretline".
    window.slopsmithViz_fretline_drums = createFactory;
    window.feedBackViz_fretline_drums = createFactory;
})();
