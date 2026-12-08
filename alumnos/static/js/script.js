const header = document.querySelector('header');

window.addEventListener('scroll', () => {
    header.classList.toggle('sticky', window.scrollY > 60);
});

// Imágenes rotativas del hero (temática musical)
const imagenes = [
    '/static/img/1.jpg',
    '/static/img/2.jpg',
    '/static/img/3.jpg',
    '/static/img/4.jpg'
];

const heroSection = document.querySelector('.hero');
const intervalo = 5000;
let indiceActual = 0;

function cambiarImagen() {
    if (!heroSection) return;
    heroSection.style.backgroundImage =
        `linear-gradient(to left, rgba(30, 183, 140, 0.7), rgba(40, 53, 167, 0.7)), url("${imagenes[indiceActual]}")`;
    indiceActual = (indiceActual + 1) % imagenes.length;
}

cambiarImagen();
setInterval(cambiarImagen, intervalo);

// Menú hamburguesa
let menu = document.querySelector('#menu-icon');
let navbar = document.querySelector('.menu');
let enlaces = document.querySelectorAll('.menu a');

if (menu && navbar) {
    menu.onclick = () => {
        navbar.classList.toggle('open');
        menu.classList.toggle('bx-x');
    };

    enlaces.forEach(link => {
        link.onclick = () => {
            navbar.classList.remove('open');
            menu.classList.remove('bx-x');
        };
    });
}

// Texto animado (Typed.js) — temática musical
if (document.querySelector('#typed')) {
    var typed = new Typed('#typed', {
        strings: [
            'DESCUBRE TU PASIÓN POR LA MÚSICA',
            'APRENDE CON PROFESORES EXPERTOS',
            'INSCRÍBETE Y COMIENZA A SONAR'
        ],
        typeSpeed: 50,
        backSpeed: 50,
        loop: true,
        cursorChar: ""
    });
}

// Slider Swiper
const swiper = new Swiper('.swiper', {
    direction: 'horizontal',
    loop: true,

    pagination: {
        el: '.swiper-pagination',
    },

    navigation: {
        nextEl: '.swiper-button-next',
        prevEl: '.swiper-button-prev',
    },

    scrollbar: {
        el: '.swiper-scrollbar',
    },
});

// Formulario de contacto
const formContacto = document.getElementById('form-contacto');
const estadoContacto = document.getElementById('contacto-estado');

if (formContacto) {
    formContacto.addEventListener('submit', (e) => {
        e.preventDefault();
        const campos = formContacto.querySelectorAll('input, select, textarea');
        let valido = true;

        campos.forEach(campo => {
            const ok = campo.checkValidity() && campo.value.trim() !== '';
            campo.classList.toggle('invalido', !ok);
            if (!ok) valido = false;
        });

        if (!valido) {
            estadoContacto.style.color = '#ffd3d3';
            estadoContacto.textContent = 'Revisa los campos marcados en rojo.';
            return;
        }

        const nombre = formContacto.nombre.value.trim();
        estadoContacto.style.color = '#c9ffd3';
        estadoContacto.textContent = `¡Gracias, ${nombre}! Tu mensaje fue enviado.`;
        formContacto.reset();
    });
}
