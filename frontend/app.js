"use strict";

const API = "/api";

const $ = (id) => document.getElementById(id);

let compromisos = [];
let filtroActivo = "all";
let versionCarga = 0;

const estados = {
    vencido: ["Vencido", "bg-light-error-container text-light-on-error-container"],
    vence_hoy: ["Vence hoy", "bg-warning-container text-on-warning-container"],
    por_vencer: ["Por vencer", "bg-warning-container text-on-warning-container"],
    en_plazo: ["En plazo", "bg-success-container text-on-success-container"],
    sin_plazo: ["Sin plazo", "bg-light-surface-container text-light-on-surface-variant"],
    completado: ["Completado", "bg-success-container text-on-success-container"]
};

// Comunicación con FastAPI

async function consultarAPI(ruta, opciones = {}) {
    const respuesta = await fetch(API + ruta, opciones);
    const datos = await respuesta.json();

    if (!respuesta.ok) {
        throw new Error(datos.mensaje || "Error de comunicación con la API.");
    }

    return datos;
}

// Disponibilidad del servicio

async function verificarServicio() {
    const punto = document.querySelector('[data-component-id="badge-dot"]');
    const indicador = punto.parentElement;

    let disponible = false;

    try {
        const datos = await consultarAPI("/salud");
        disponible = datos.estado === "ok";
    } catch {
        disponible = false;
    }

    indicador.className =
        "inline-flex items-center gap-2 px-3 py-1 rounded-full " +
        (disponible
            ? "bg-success-container text-on-success-container"
            : "bg-light-error-container text-light-on-error-container");

    punto.className =
        "inline-block w-2 h-2 rounded-full " +
        (disponible ? "bg-success" : "bg-light-error");

    punto.nextElementSibling.textContent =
        disponible ? "API disponible" : "API no disponible";

    punto.setAttribute("aria-label",
        disponible ? "API disponible" : "API no disponible");
}

// Crear elementos visuales de forma segura

function crearElemento(etiqueta, texto, clases = "") {
    const elemento = document.createElement(etiqueta);
    elemento.textContent = texto;
    elemento.className = clases;
    return elemento;
}

function formatearFecha(fecha) {
    if (!fecha) return "Sin plazo";
    return fecha.split("-").reverse().join("/");
}

// Cargar compromisos reales

async function cargarCompromisos() {
    const version = ++versionCarga;

    compromisos = [];
    actualizarIndicadores();
    mostrarCompromisos();

    $("table-count-label").textContent = "Cargando compromisos...";

    try {
        const fecha = $("reference-date").value;

        const ruta = fecha
            ? "/compromisos?fecha_referencia=" + encodeURIComponent(fecha)
            : "/compromisos";

        const datos = await consultarAPI(ruta);

        if (version !== versionCarga) return;

        compromisos = datos.sort((a, b) =>
            (a.fecha_limite || "9999-12-31").localeCompare(
                b.fecha_limite || "9999-12-31"
            )
        );

        actualizarIndicadores();
        mostrarCompromisos();

    } catch (error) {
        if (version !== versionCarga) return;

        $("table-count-label").textContent =
            "No fue posible cargar los compromisos.";

        console.error(error);
    }
}

// Indicadores y contadores

function actualizarIndicadores() {
    const contar = (alerta) =>
        compromisos.filter(c => c.alerta === alerta).length;

    $("kpi-total").textContent = compromisos.length;
    $("kpi-overdue").textContent = contar("vencido");
    $("kpi-due-soon").textContent =
        contar("por_vencer") + contar("vence_hoy");
    $("kpi-completed").textContent = contar("completado");

    const proyectos = new Set(compromisos.map(c => c.proyecto));

    $("kpi-total").nextElementSibling.textContent =
        proyectos.size + " programa(s) B2U";

    const alertas =
        contar("vencido") + contar("vence_hoy") + contar("por_vencer");

    document.querySelectorAll('a[href="#alertas"]').forEach(enlace => {
        const contador = enlace.lastElementChild;
        contador.textContent = alertas;
        contador.setAttribute("aria-label", alertas + " alertas activas");
    });

    document.querySelectorAll(".filter-chip").forEach(boton => {
        const clave = boton.dataset.filter.replaceAll("-", "_");
        const etiqueta = boton.querySelector("span");

        etiqueta.textContent = clave === "all"
            ? `Todos (${compromisos.length})`
            : `${estados[clave][0]} (${contar(clave)})`;
    });
}

// Mostrar y filtrar compromisos

function mostrarCompromisos() {
    const tabla = $("commitments-tbody");
    tabla.replaceChildren();

    const busqueda = $("table-search").value.toLowerCase().trim();

    const visibles = compromisos.filter(c => {
        const coincideEstado = filtroActivo === "all" ||
            c.alerta === filtroActivo ||
            (filtroActivo === "alertas" &&
                ["vencido", "vence_hoy", "por_vencer"].includes(c.alerta));

        const texto = [
            c.proyecto, c.compromiso, c.responsable, c.id
        ].join(" ").toLowerCase();

        return coincideEstado && texto.includes(busqueda);
    });

    visibles.forEach(c => {
        const fila = document.createElement("tr");
        fila.className = "hover:bg-light-surface-container-low";

        const proyecto = crearElemento("td", "", "px-4 py-4");

        proyecto.append(
            crearElemento("div", c.proyecto, "font-semibold"),
            crearElemento("div", c.id, "text-xs font-mono")
        );

        fila.append(
            proyecto,
            crearElemento("td", c.compromiso, "px-4 py-4"),
            crearElemento("td", c.responsable || "Sin responsable", "px-4 py-4"),
            crearElemento("td", formatearFecha(c.fecha_limite), "px-4 py-4 text-sm")
        );

        const estado = estados[c.alerta] ||
            ["Desconocido", "bg-gray-100 text-gray-700"];

        const celda = crearElemento("td", "", "px-4 py-4");

        celda.append(
            crearElemento("span", estado[0],
                "inline-flex rounded-full px-3 py-1 text-xs " + estado[1])
        );

        fila.append(celda);
        tabla.append(fila);
    });

    $("table-count-label").textContent =
        `Mostrando ${visibles.length} de ${compromisos.length} compromisos`;
}

// Filtros del dashboard

function seleccionarFiltro(filtro) {
    filtroActivo = filtro;

    document.querySelectorAll(".filter-chip").forEach(boton => {
        const activo =
            boton.dataset.filter.replaceAll("-", "_") === filtro;

        boton.className = "filter-chip px-3 py-1 rounded-full text-xs " +
            (activo
                ? "bg-light-secondary text-light-on-secondary"
                : "bg-white border border-light-outline-variant");

        boton.setAttribute("aria-pressed", String(activo));
    });

    mostrarCompromisos();
}

document.querySelectorAll(".filter-chip").forEach(boton => {
    boton.addEventListener("click", () => {
        seleccionarFiltro(boton.dataset.filter.replaceAll("-", "_"));
    });
});

document.querySelectorAll('a[href="#alertas"]').forEach(enlace => {
    enlace.addEventListener("click", evento => {
        evento.preventDefault();
        seleccionarFiltro("alertas");
        $("compromisos").scrollIntoView();
    });
});

$("reference-date").addEventListener("change", cargarCompromisos);
$("table-search").addEventListener("input", mostrarCompromisos);

// Asistente documental

const tituloFuentes = $("asistente-ia").querySelector("h3");
const panelFuentes = tituloFuentes.parentElement.parentElement;

const tituloRespuesta = $("ai-answer-text")
    .parentElement.querySelector("div span:last-child");

function mostrarFuentes(fuentes) {
    panelFuentes.querySelectorAll("article").forEach(a => a.remove());

    tituloFuentes.textContent = `Fuentes consultadas (${fuentes.length})`;

    fuentes.forEach((fuente, i) => {
        const tarjeta = crearElemento(
            "article",
            `[${i + 1}] ${fuente}`,
            "bg-light-surface-container-low border rounded-md p-3 text-sm break-all"
        );

        panelFuentes.append(tarjeta);
    });
}

$("ai-query-form").addEventListener("submit", async evento => {
    evento.preventDefault();

    const entrada = $("ai-query-input");
    const pregunta = entrada.value.trim();

    if (pregunta.length < 3 || pregunta.length > 500) {
        $("ai-answer-text").textContent =
            "La pregunta debe contener entre 3 y 500 caracteres.";
        return;
    }

    const boton = evento.currentTarget.querySelector('[type="submit"]');

    boton.disabled = true;
    entrada.disabled = true;

    $("ai-question-text").textContent = pregunta;
    $("ai-answer-text").textContent = "Procesando consulta...";
    tituloRespuesta.textContent = "Respuesta";
    mostrarFuentes([]);

    try {
        const datos = await consultarAPI("/consultas", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({pregunta})
        });

        $("ai-answer-text").textContent = datos.respuesta;

        tituloRespuesta.textContent = datos.fuentes.length
            ? "Respuesta con fuentes"
            : "Respuesta sin fuentes";

        mostrarFuentes(datos.fuentes);
        entrada.value = "";

    } catch (error) {
        $("ai-answer-text").textContent = error.message;

    } finally {
        boton.disabled = false;
        entrada.disabled = false;
    }
});

$("quick-prompt-btn").addEventListener("click", () => {
    $("ai-query-input").value =
        "¿Quién debe revisar las actividades CORE pendientes?";

    $("ai-query-input").focus();
});

// Menú para pantallas pequeñas

$("mobile-menu-btn").addEventListener("click", () => {
    const menu = $("mobile-drawer");
    menu.hidden = !menu.hidden;

    $("mobile-menu-btn").setAttribute("aria-expanded", String(!menu.hidden));
});

// Inicialización de ProjectPulse

$("ai-question-text").textContent = "Aún no has realizado una consulta.";
$("ai-answer-text").textContent = "Escribe una pregunta para comenzar.";
tituloRespuesta.textContent = "Respuesta";
mostrarFuentes([]);

verificarServicio();
cargarCompromisos();