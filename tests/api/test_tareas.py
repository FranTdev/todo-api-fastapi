def test_crear_tarea(client):
    response = client.post(
        "/api/v1/tareas/",
        json={
            "titulo": "Estudiar Pytest",
            "descripcion": "Probar endpoints del To-Do"
            }
    )
    data = response.json()

    assert response.status_code == 201
    assert data["titulo"] == "Estudiar Pytest"
    assert data["completada"] is False
    assert "id" in data

def test_listar_tareas(client):
    client.post("/api/v1/tareas", json={"titulo": "Tarea 1"})
    client.post("/api/v1/tareas", json={"titulo": "Tarea 2"})

    response = client.get("/api/v1/tareas")
    data = response.json()

    assert response.status_code == 200
    assert len(data) == 2

def test_obtener_tarea_por_id(client):
    crear_res = client.post("/api/v1/tareas/", json={"titulo": "Tarea especifica"})
    tarea_id = crear_res.json()["id"]

    response = client.get(f"/api/v1/tareas/{tarea_id}")
    data = response.json()

    assert response.status_code == 200
    assert data["titulo"] == "Tarea especifica"
    assert data["titulo"] != "Tarea especifca"

def test_obtener_tarea_no_existente(client):
    response = client.get("/api/v1/tareas/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Tarea no encontrada"

def test_actualizar_tarea(client):
    crear_res = client.post("api/v1/tareas/", json={"titulo": "Tarea vieja"})
    tarea_id = crear_res.json()["id"]

    response = client.patch(
        f"/api/v1/tareas/{tarea_id}",
        json={"titulo": "Tarea actualizada", "completada": True}
    )
    data = response.json()

    assert response.status_code == 200
    assert data["titulo"] == "Tarea actualizada"
    assert data["completada"] is True

def test_eliminar_tarea(client):
    crear_res = client.post("/api/v1/tareas/", json={"titulo": "Tarea a borrar"})
    tarea_id = crear_res.json()["id"]

    del_response = client.delete(f"/api/v1/tareas/{tarea_id}")
    assert del_response.status_code == 204

    get_response = client.get(f"/api/v1/tareas/{tarea_id}")
    assert get_response.status_code == 404

def test_actualizar_tarea_inexistente(client):
    response = client.patch("/api/v1/tareas/9999", json={"titulo": "No existo"})
    assert response.status_code == 404

def test_eliminar_tarea_inexistente(client):
    response = client.delete("/api/v1/tareas/9999")
    assert response.status_code == 404

def test_actualizar_tarea_con_null_devuelve_422(client):
    tarea_id = client.post("/api/v1/tareas/", json={"titulo": "Tarea"}).json()["id"]

    assert client.patch(f"/api/v1/tareas/{tarea_id}", json={"titulo": None}).status_code == 422
    assert client.patch(f"/api/v1/tareas/{tarea_id}", json={"completada": None}).status_code == 422

    response = client.patch(f"/api/v1/tareas/{tarea_id}", json={"descripcion": None})
    assert response.status_code == 200
    assert response.json()["titulo"] == "Tarea"
