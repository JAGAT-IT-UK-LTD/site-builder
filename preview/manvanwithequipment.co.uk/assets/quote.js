/* Quote form: start timer, prefill from ?job=, live "from" price, show an error after a failed send. Prices match docs/VAN-PRICE-RESEARCH.md. */
(function () {
  var f = document.querySelector('form.quote'); if (!f) return;
  if (f.t0) f.t0.value = String(Date.now());
  var q = new URLSearchParams(location.search);
  if (q.get('failed')) { var e = document.getElementById('err'); if (e) { e.hidden = false; e.scrollIntoView({ block: 'center' }); } }
  var jobs = { move: 'Flat or house move: ', item: 'One item: ', collection: 'Collection from a shop or seller: ', student: 'Student or small office move: ' };
  var items = document.getElementById('items');
  if (items && jobs[q.get('job')] && !items.value) items.value = jobs[q.get('job')];
  if (q.get('job') === 'item' || q.get('job') === 'collection') { f.van_size.value = 'Medium van'; }
  var d = f.move_date; if (d) { var t = new Date(); d.min = t.toISOString().slice(0, 10); }
  var rate = { 'Driver only': 45, 'Driver and 1 helper': 80, 'Driver and 2 helpers': 95 };
  var people = { 'Driver only': '1 person', 'Driver and 1 helper': '2 people', 'Driver and 2 helpers': '3 people' };
  var out = document.getElementById('from'), note = document.getElementById('fromnote');
  function show() {
    var h = f.helpers.value, r = rate[h] || 80;
    out.textContent = 'from £' + (r * 2);
    note.textContent = '£' + r + ' an hour for ' + (people[h] || '2 people') + ', 2 hour minimum. Your fixed price comes with the call.';
  }
  f.helpers.addEventListener('change', show); show();
  f.addEventListener('submit', function (ev) {
    if (!f.checkValidity()) { ev.preventDefault(); f.reportValidity(); }
  });
})();
