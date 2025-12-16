const API = "http://127.0.0.1:8000/client";

function showSection(section) {
  document.querySelectorAll('.content-section')
    .forEach(sec => sec.style.display = 'none');

  if (section) {
    document.getElementById(section).style.display = 'block';
  }
}

// 👉 Tela inicial ao carregar
document.addEventListener("DOMContentLoaded", () => {
  showSection("inicio");
});

function renderTabela(clientes) {
  const tbody = document.getElementById("tabelaClientes"); // ✅ CORRETO
  tbody.innerHTML = "";

  if (!clientes || clientes.length === 0) {
    tbody.innerHTML = `
      <tr>
        <td colspan="5" class="text-center">
          Nenhum cliente encontrado
        </td>
      </tr>
    `;
    return;
  }

  clientes.forEach(c => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${c.id}</td>
      <td>${c.nome}</td>
      <td>${c.email}</td>
      <td>${c.telefone}</td>
      <td>${c.data_cadastro}</td>
    `;
    tbody.appendChild(tr);
  });
}


async function criarCliente() {
  const nome = document.getElementById("nome").value;
  const email = document.getElementById("email").value;
  const telefone = document.getElementById("telefone").value;
  const hoje = new Date().toISOString().split("T")[0];

  const res = await fetch(`${API}/clientes`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      nome,
      email,
      telefone,
      data_cadastro: hoje
    })
  });

  const data = await res.json();
  alert(data.mensagem);

  document.getElementById("nome").value = "";
  document.getElementById("email").value = "";
  document.getElementById("telefone").value = "";
}


async function listarClientes() {
  const res = await fetch(`${API}/clientes`);
  const clientes = await res.json();
  renderTabela(clientes);
}


async function buscarCliente() {
  const id = document.getElementById("buscarId").value;

  if (!id) {
    alert("Informe o ID");
    return;
  }

  const res = await fetch(`${API}/clientes/${id}`);

  if (!res.ok) {
    renderTabela([]);
    alert("Cliente não encontrado");
    return;
  }

  const cliente = await res.json();

  showSection('listar');

  renderTabela([cliente]);
}



async function clienteMaisAntigo() {
  const res = await fetch(`${API}/clientes/mais-antigo`);

  if (!res.ok) {
    alert("Nenhum cliente cadastrado");
    return;
  }

  const cliente = await res.json();
  renderTabela([cliente]);
}


async function atualizarCliente() {
  const id = document.getElementById("updateId").value;
  const campo = document.getElementById("campo").value;
  const valor = document.getElementById("valor").value;

  if (!id || !valor) {
    alert("Preencha todos os campos");
    return;
  }

  const res = await fetch(
    `${API}/clientes/${id}?campo=${campo}&valor=${valor}`,
    { method: "PATCH" }
  );

  const data = await res.json();
  alert(data.mensagem);

  listarClientes();
}

async function removerCliente() {
  const id = document.getElementById("deleteId").value;

  if (!id) {
    alert("Informe o ID");
    return;
  }

  const res = await fetch(`${API}/clientes/${id}`, {
    method: "DELETE"
  });

  const data = await res.json();
  alert(data.mensagem);

  listarClientes();
}
