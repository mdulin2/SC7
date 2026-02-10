const resizer = document.querySelector('.resizer');
const leftColumn = document.querySelector('.column-left');
const rightColumn = document.querySelector('.column-right');

let isResizing = false;

resizer.addEventListener('mousedown', (e) => {
  isResizing = true;
  document.addEventListener('mousemove', handleMouseMove);
  document.addEventListener('mouseup', handleMouseUp);
});

function handleMouseMove(e) {
  if (!isResizing) return;

  const containerWidth = resizer.parentElement.offsetWidth;
  const newLeftWidth = e.clientX;
  const newRightWidth = containerWidth - newLeftWidth - resizer.offsetWidth;

  // Set minimum widths to prevent columns from disappearing
  const minWidth = 50; 
  if (newLeftWidth < minWidth || newRightWidth < minWidth) {
    return;
  }

  leftColumn.style.width = `${newLeftWidth}px`;
  rightColumn.style.width = `${newRightWidth}px`;
}

function handleMouseUp() {
  isResizing = false;
  document.removeEventListener('mousemove', handleMouseMove);
  document.removeEventListener('mouseup', handleMouseUp);
}

leftColumn.style.width = `${leftColumn.clientWidth}px`;
rightColumn.style.width = `${rightColumn.clientWidth}px`;
