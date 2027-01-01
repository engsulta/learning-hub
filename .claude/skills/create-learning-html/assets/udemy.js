(() => {
  const key = 'learningHubUdemySite';
  const hub = parent !== window && document.referrer && new URL(document.referrer).origin === location.origin;
  const valid = value => /^[a-z0-9][a-z0-9-]*\.udemy\.com$/.test(value);
  let site = 'www.udemy.com';
  function apply(value) {
    if (!valid(value)) return;
    site = value;
    document.querySelectorAll('.lectures a').forEach(link => {
      if (valid(link.hostname)) link.hostname = site;
    });
    document.querySelectorAll('.udemy-settings input').forEach(input => input.value = site);
  }
  window.addEventListener('message', event => {
    if (hub && event.source === parent && event.origin === location.origin) apply(event.data?.udemySite);
  });
  document.querySelectorAll('.udemy-settings').forEach(row => {
    const input = row.querySelector('input'), feedback = row.querySelector('small');
    row.querySelector('button').onclick = () => {
      const host = input.value.trim().toLowerCase().replace(/^https:\/\//, '').split('/')[0] || 'www.udemy.com';
      if (!valid(host)) {
        feedback.textContent = 'Enter a site such as company.udemy.com.';
        return;
      }
      apply(host);
      if (hub) parent.postMessage({udemySite: host}, location.origin);
      else try { localStorage.setItem(key, host) } catch {}
      feedback.textContent = 'Links updated for ' + site;
    };
  });
  if (hub) parent.postMessage({requestUdemySite: true}, location.origin);
  else try { apply(localStorage.getItem(key)) } catch {}
})();
