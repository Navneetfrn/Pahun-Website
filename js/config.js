// Public settings for the website's forms. All three values are public by design.
// Empty values = forms are kept only in the visitor's browser (preview mode).
window.PAHUN = {
  supabaseUrl: 'https://ygpybqitwvmnfvnztccu.supabase.co',
  supabaseAnonKey: '',      // Supabase > Project Settings > API keys > publishable key
  turnstileSiteKey: '',     // Cloudflare > Turnstile > site key (set TURNSTILE_SECRET in Supabase too)
};
