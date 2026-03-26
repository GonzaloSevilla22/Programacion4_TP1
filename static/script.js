function login() {
    let user = document.getElementById("user").value;
    let pass = document.getElementById("pass").value;

    fetch(`/login?user=${user}&pass=${pass}`)
        .then(res => res.json())
        .then(data => {
            if (data.respuesta === "OK") {
                window.location.href = "/lista.html";
            } else {
                document.getElementById("mensaje").innerText = data.mje;
            }
        });
}

function cargarUsuarios(filtro="") {
    fetch(`/lista?action=BUSCAR&usuario=${filtro}`)
        .then(res => res.json())
        .then(data => {
            let tabla = document.getElementById("tabla");
            let mensaje = document.getElementById("sinResultados");

            tabla.innerHTML = "";

            if (data.length === 0) {
                mensaje.innerText = "No se encontraron resultados";
                return;
            } else {
                mensaje.innerText = "";
            }

            data.forEach(u => {
                let fila = document.createElement("tr");

                fila.className = (u.bloqueado === "Y") ? "bloqueado" : "activo";

                fila.innerHTML = `
                    <td>${u.id}</td>
                    <td>${u.usuario}</td>
                    <td>${u.bloqueado}</td>
                    <td>${u.apellido}</td>
                    <td>${u.nombre}</td>
                    <td><button onclick="cambiarEstado(${u.id},'Y')">Bloquear</button></td>
                    <td><button onclick="cambiarEstado(${u.id},'N')">Desbloquear</button></td>
                `;

                tabla.appendChild(fila);
            });
        });
}

function buscar() {
    let texto = document.getElementById("busqueda").value;
    cargarUsuarios(texto);
}

function cambiarEstado(id, estado) {
    fetch(`/lista?action=BLOQUEAR&idUser=${id}&estado=${estado}`)
        .then(res => res.json())
        .then(() => cargarUsuarios());
}

window.onload = () => cargarUsuarios();