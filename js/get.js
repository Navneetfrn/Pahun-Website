// pahun.in/get: one link for printed QR codes. Put each store's link here when the app is live
// there; phones are then sent straight to their store. Empty means "stay on the page".
(function () {
  var STORES = {
    android: '', // https://play.google.com/store/apps/details?id=in.pahun.app
    ios: '' // https://apps.apple.com/app/id...
  };
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var target = /Android/.test(ua) ? STORES.android : ios ? STORES.ios : '';
  if (target) location.replace(target);
})();
