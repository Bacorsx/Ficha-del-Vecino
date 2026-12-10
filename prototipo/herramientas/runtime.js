window.DCLogic = function DCLogic(props){ this.props = props || {}; this.state = {}; };
window.DCLogic.prototype.setState = function(p){
  var self = this;
  if (typeof p === "function") p = p(self.state);
  self.state = Object.assign({}, self.state, p);
  if (!self.__q){ self.__q = true; Promise.resolve().then(function(){ self.__q = false; if (window.__dcRender) window.__dcRender(); }); }
};
//__SPLIT__
(function(){
"use strict";
var D = window.__DC;
var SVGNS = "http://www.w3.org/2000/svg";
var HOLE = /\{\{\s*([^}]*?)\s*\}\}/g;
var ONE = /^\s*\{\{\s*([^}]*?)\s*\}\}\s*$/;
var BOOL = {checked:1, disabled:1, readonly:1, selected:1, hidden:1, required:1, open:1, multiple:1};
function look(path, sc){
  if (path === "true") return true;
  if (path === "false") return false;
  if (path === "null") return null;
  if (/^-?\d+(\.\d+)?$/.test(path)) return Number(path);
  if (/^'.*'$|^".*"$/.test(path)) return path.slice(1, -1);
  var p = path.split("."), v = sc;
  for (var i = 0; i < p.length; i++){ if (v == null) return undefined; v = v[p[i]]; }
  return v;
}
function str(v){ return v == null || v === false ? (v === false ? "false" : "") : String(v); }
function interp(s, sc){ return s.replace(HOLE, function(_, p){ return str(look(p, sc)); }); }
function bind(el, type){
  el.__hb = el.__hb || {};
  if (el.__hb[type]) return;
  el.__hb[type] = true;
  el.addEventListener(type, function(e){ var f = el.__h && el.__h[type]; if (typeof f === "function") f(e); });
}
function build(node, sc, ns, out){
  if (typeof node === "string"){ out.push(document.createTextNode(interp(node, sc))); return; }
  var tag = node[0], at = node[1], ch = node[2], i;
  if (tag === "sc-if"){
    if (look((ONE.exec(at.value || "") || [0, "false"])[1], sc)) for (i = 0; i < ch.length; i++) build(ch[i], sc, ns, out);
    return;
  }
  if (tag === "sc-for"){
    var list = look((ONE.exec(at.list || "") || [0, ""])[1], sc) || [], as = at.as || "item";
    for (var k = 0; k < list.length; k++){
      var s2 = Object.create(sc); s2[as] = list[k]; s2[as + "Index"] = k;
      for (i = 0; i < ch.length; i++) build(ch[i], s2, ns, out);
    }
    return;
  }
  var nns = tag === "svg" ? SVGNS : (tag === "foreignObject" ? null : ns);
  var el = nns ? document.createElementNS(nns, tag) : document.createElement(tag);
  el.__p = {};
  for (var name in at){
    var raw = at[name], m = ONE.exec(raw);
    if (/^on[A-Za-z]+$/.test(name) && m){
      el.__h = el.__h || {};
      var type = name.slice(2).toLowerCase();
      el.__h[type] = look(m[1], sc); bind(el, type);
      continue;
    }
    if (m && (name === "value" || BOOL[name.toLowerCase()])){
      var v = look(m[1], sc);
      el.__p[name === "value" ? "value" : name.toLowerCase()] = name === "value" ? str(v) : !!v;
      if (name === "value") el.setAttribute("value", str(v)); else if (v) el.setAttribute(name, "");
      continue;
    }
    if (m){ var vv = look(m[1], sc); if (vv == null) continue; el.setAttribute(name, str(vv)); continue; }
    el.setAttribute(name, interp(raw, sc));
  }
  var kids = [];
  for (i = 0; i < ch.length; i++) build(ch[i], sc, nns, kids);
  for (i = 0; i < kids.length; i++) el.appendChild(kids[i]);
  applyProps(el, el.__p);
  out.push(el);
}
function applyProps(el, p){
  if ("value" in p && el.value !== p.value) el.value = p.value;
  if ("checked" in p) el.checked = p.checked;
  if ("readonly" in p) el.readOnly = p.readonly;
  if ("disabled" in p) el.disabled = p.disabled;
}
function patchChildren(parent, kids){
  var i, old = parent.childNodes;
  for (i = 0; i < kids.length; i++){
    var o = old[i], n = kids[i];
    if (!o){ parent.appendChild(n); continue; }
    if (o.nodeType !== n.nodeType || o.nodeName !== n.nodeName){ parent.replaceChild(n, o); continue; }
    if (o.nodeType === 3){ if (o.data !== n.data) o.data = n.data; continue; }
    patchEl(o, n);
  }
  while (parent.childNodes.length > kids.length) parent.removeChild(parent.lastChild);
}
function patchEl(o, n){
  var a, i;
  for (i = o.attributes.length - 1; i >= 0; i--){ a = o.attributes[i]; if (!n.hasAttribute(a.name)) o.removeAttribute(a.name); }
  for (i = 0; i < n.attributes.length; i++){ a = n.attributes[i]; if (o.getAttribute(a.name) !== a.value) o.setAttribute(a.name, a.value); }
  o.__h = n.__h;
  if (n.__h) for (var t in n.__h) bind(o, t);
  patchChildren(o, Array.prototype.slice.call(n.childNodes));
  applyProps(o, n.__p || {});
}
var props = {};
for (var k in D.defaults) props[k] = D.defaults[k];
var comp;
try { comp = new Component(props); } catch (e) { comp = new window.DCLogic(props); console.error(e); }
if (!comp.state) comp.state = {};
var root = document.getElementById("dc-root");
function render(){
  var vals;
  try { vals = comp.renderVals ? comp.renderVals() : {}; } catch (e) { console.error(e); return; }
  var out = [];
  for (var i = 0; i < D.tree.length; i++) build(D.tree[i], vals, null, out);
  patchChildren(root, out);
  if (comp.componentDidUpdate && render.done) try { comp.componentDidUpdate(); } catch (e) {}
}
window.__dcRender = render;
render(); render.done = true;
if (comp.componentDidMount) try { comp.componentDidMount(); } catch (e) {}
document.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest("a[href]");
  if (!a) return;
  var h = a.getAttribute("href");
  if (/\.dc\.html(#.*)?$/.test(h)){ e.preventDefault(); parent.postMessage({dcOpen: h.replace(/#.*$/, "")}, "*"); }
  else if (/^#/.test(h)) { return; }
  else if (/^(https?:|mailto:|tel:)/.test(h)) { e.preventDefault(); }
});
})();
