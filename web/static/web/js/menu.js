// Menú de móvil: dos líneas para abrir y una equis para cerrar.
const barra = document.querySelector('[data-barra]');
const boton = barra.querySelector('.barra__boton');

function cambiarMenu(abierto) {
  barra.classList.toggle('barra--abierta', abierto);
  boton.setAttribute('aria-expanded', abierto);
  boton.setAttribute('aria-label', abierto ? boton.dataset.cerrar : boton.dataset.abrir);
}

const estaAbierto = () => boton.getAttribute('aria-expanded') === 'true';

boton.addEventListener('click', () => cambiarMenu(!estaAbierto()));

document.addEventListener('keydown', (evento) => {
  if (evento.key === 'Escape' && estaAbierto()) {
    cambiarMenu(false);
    boton.focus();
  }
});

document.addEventListener('click', (evento) => {
  if (estaAbierto() && !barra.contains(evento.target)) cambiarMenu(false);
});
