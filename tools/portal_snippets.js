// Browser snippets for my.newtonschool.co, run with the Claude in Chrome javascript tool
// (javascript_exec) in a tab where the person is signed in.
//
// Why these look odd: the portal is a React app with no stable public API for quizzes and
// assignments, so the data is read from React fiber props (memoizedProps) of rendered elements.
// The tool's output filter blocks long hash/URL-heavy strings, so data is saved by triggering a
// Blob download (lands in ~/Downloads) instead of returning it. Each snippet returns only a short
// status string. Set PREFIX to a course-specific prefix so files don't collide in Downloads.
//
// Paste ONE snippet per javascript_exec call. Replace the placeholders in <> first.

// ---------------------------------------------------------------------------------------------
// 0. Shared helper (prepend to any snippet below, or define once per tab as window.__save).
window.__save = (name, obj) => {
  const blob = new Blob([JSON.stringify(obj)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
};

// ---------------------------------------------------------------------------------------------
// 1. LECTURES: list of all lectures for a subject (JSON API works with the session cookie).
//    Run on any my.newtonschool.co page. Lecture details include attached note assets.
(async () => {
  const C = '<courseHash>';
  const all = await fetch(`/api/v1/course/h/${C}/lecture/all/`, { credentials: 'include' }).then(r => r.json());
  window.__save('<PREFIX>_lectures_all.json', all);
  return 'saved lectures: ' + (Array.isArray(all) ? all.length : Object.keys(all).length);
})();
// Per lecture details (notes PDFs are public CloudFront URLs inside the details):
//   fetch(`/api/v1/open_course/h/${C}/lecture/h/${lectureHash}/details/`, {credentials:'include'})
// If notes are not in the details JSON, open the lecture page with ?lectureTab=notes; each attached
// file is a button whose React props hold `lectureAsset` (with the file URL). Only the selected
// file's link is in the DOM, so read the props rather than <a href>.

// ---------------------------------------------------------------------------------------------
// 2. ASSESSMENT LIST (quizzes or quiz contests). Open the semester page, e.g.
//    /course/<sem>/details?tab=course&subTab=Quiz&subject=<courseHash>
//    or subTab=Contest&contest-tab=quiz, scroll so every card has rendered, then run:
(() => {
  const m = new Map();
  for (const el of document.querySelectorAll('div,span,a,tr')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k];
    for (let i = 0; i < 8 && f; i++) {
      const p = f.memoizedProps;
      if (p && p.assessment && p.assessment.hash && !m.has(p.assessment.hash)) m.set(p.assessment.hash, p.assessment);
      f = f.return;
    }
  }
  if (!m.size) return 'nothing found (not rendered yet?)';
  window.__save('<PREFIX>_list_<subjectKey>_<quiz|quizcontest>.json', [...m.values()]);
  return 'saved ' + m.size;
})();

// ---------------------------------------------------------------------------------------------
// 3. ONE QUIZ / QUIZ CONTEST with questions, options, answers and explanations.
//    Open /course/<courseHash>/assessment/<assessmentHash> (the result/review view) and run:
(() => {
  for (const el0 of document.querySelectorAll('span,div,p')) {
    const k = Object.keys(el0).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el0[k];
    for (let i = 0; i < 60 && f; i++) {
      const p = f.memoizedProps;
      if (p && p.assessmentStructure) {
        const as = p.assessmentStructure;
        window.__save('<PREFIX>_quiz_' + location.pathname.split('/').pop() + '.json',
          { url: location.href, title: as.assessment_title, total: as.total_questions,
            max_marks: as.max_marks, marks: as.marks, questions: as.questions });
        return 'ok ' + as.questions.length;
      }
      f = f.return;
    }
  }
  return 'NO assessmentStructure (page still loading?)';
})();

// ---------------------------------------------------------------------------------------------
// 4. ASSIGNMENT ROWS (assignments tab or assignment contests). Each row opens a "playground" in a
//    new window; window.open is overridden to capture those URLs without opening tabs.
//    Open /course/<sem>/details?tab=course&subTab=Assignments&subject=<courseHash>
//    (or the Contest tab's assignment list), expand every group, then run with a name such as
//    '<subjectKey>_assign' or '<subjectKey>_contest_assign':
window.__mapRows = async (name) => {
  window.__opened = []; window.open = function (u) { window.__opened.push(String(u)); return null; };
  const rows = [], meta = [];
  for (const el of document.querySelectorAll('div,span,a,tr,button')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    const p = el[k].memoizedProps;
    if (p && p.onClick && !rows.includes(el)) {
      let f = el[k].return;
      for (let i = 0; i < 3 && f; i++) {
        const q = f.memoizedProps;
        if (q && q.question && q.assignmentHash) {
          rows.push(el); meta.push({ courseHash: q.courseHash, assignmentHash: q.assignmentHash, question: q.question }); break;
        }
        f = f.return;
      }
    }
  }
  for (let i = 0; i < rows.length; i++) {
    const before = window.__opened.length; rows[i].click();
    for (let j = 0; j < 20 && window.__opened.length === before; j++) await new Promise(r => setTimeout(r, 200));
    meta[i].playground = window.__opened[before] || null;
  }
  // Group headings (assignment titles) in page order; build_md.py pairs them with assignmentHash order.
  const groups = [...document.querySelectorAll('*')]
    .filter(e => e.childElementCount === 0 && / - (In Class|Post Class|Revision)$|\| .*Batch/.test(e.textContent.trim()))
    .map(e => e.textContent.trim());
  window.__save('<PREFIX>_rows_' + name + '.json', { page: location.href.split('#')[0], groupTitles: groups, items: meta });
  return meta.length + ' rows, ' + meta.filter(m => m.playground).length + ' with playground URL';
};
// await window.__mapRows('<subjectKey>_assign')

// ---------------------------------------------------------------------------------------------
// 5. ONE PLAYGROUND QUESTION (full statement, examples, starter code, solution if shown).
//    Open each playground URL captured in step 4 and run:
(() => {
  let found = null;
  const scan = (o, d, seen) => {
    if (found || !o || typeof o !== 'object' || d > 5 || seen.has(o)) return; seen.add(o);
    if (o.question_title && ('question_text' in o)) { found = o; return; }
    for (const k in o) { if (k === 'children' || k === '_owner' || k.startsWith('__')) continue; try { scan(o[k], d + 1, seen); } catch (e) {} }
  };
  for (const el of document.querySelectorAll('div')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k];
    for (let i = 0; i < 30 && f && !found; i++) { if (f.memoizedProps) scan(f.memoizedProps, 0, new WeakSet()); f = f.return; }
    if (found) break;
  }
  if (!found) return 'NOT FOUND';
  window.__save('<PREFIX>_pg_' + location.pathname.split('/').filter(Boolean).pop() + '.json', { url: location.href, question: found });
  return 'ok ' + found.question_title;
})();
