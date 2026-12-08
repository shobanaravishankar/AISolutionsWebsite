(() => {
  'use strict';
  const dialog = document.getElementById('demo-player-dialog');
  const video = document.getElementById('business-demo-player');
  if (!dialog || !video || typeof dialog.showModal !== 'function') return;
  const title = document.getElementById('demo-player-title');
  const status = document.getElementById('demo-player-status');
  let opener;
  let playAttempt = 0;
  const cleanup = () => {
    playAttempt++;
    video.pause();
    video.removeAttribute('src');
    video.querySelectorAll('track').forEach(track => track.remove());
    video.load();
    document.body.classList.remove('demo-is-playing');
    opener?.focus({preventScroll:true});
  };
  document.querySelectorAll('.demo-watch[data-demo]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      const id = link.dataset.demo;
      const path = `assets/business-demos/${link.dataset.mediaBase || id}`;
      title.textContent = link.querySelector('h2').textContent;
      document.getElementById('demo-player-industry').textContent = `${link.querySelector('.demo-industry').textContent} · 5-minute illustrative demo`;
      document.getElementById('demo-transcript').href = `${path}-transcript.txt`;
      document.getElementById('demo-download').href = link.getAttribute('href');
      video.poster = `assets/business-demos/${id}.webp`;
      video.src = link.getAttribute('href');
      video.setAttribute('aria-label',title.textContent);
      const track = document.createElement('track');
      track.kind = 'captions'; track.label = 'English'; track.srclang = 'en'; track.src = `${path}.vtt`;
      video.append(track);
      status.textContent = 'Loading demo…';
      // A direct watch action starts playback. No video is loaded on page entry.
      dialog.showModal();
      document.body.classList.add('demo-is-playing');
      const attempt = ++playAttempt;
      video.play().catch(() => {
        if (attempt === playAttempt && dialog.open) status.textContent = 'Press play in the video controls, or download the video below.';
      });
    });
  });
  document.getElementById('demo-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', cleanup);
  dialog.addEventListener('click', event => {
    if(event.target !== dialog) return;
    const bounds=dialog.getBoundingClientRect();
    if(event.clientX<bounds.left || event.clientX>bounds.right || event.clientY<bounds.top || event.clientY>bounds.bottom) dialog.close();
  });
  video.addEventListener('playing', () => {status.textContent = 'Playing · Use CC for English captions.';});
  video.addEventListener('pause', () => {if(dialog.open) status.textContent='Paused · Continue when you’re ready.';});
  video.addEventListener('ended', () => {status.textContent='Demo complete · Close to choose another industry.';});
  video.addEventListener('error', () => {if(dialog.open) status.textContent='This video could not load. Try the download link below.';});
})();
