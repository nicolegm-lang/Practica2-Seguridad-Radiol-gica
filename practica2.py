
gamma_constants = {
    "F-18": 0.143   # µSv·m^2/(MBq·h) aprox.
}

def actividad_MBq(xdot_uSv_h, d_m, radionuclido):
    """
    Calcula la actividad A (en MBq) dada la tasa de exposición, distancia y radionúclido.
    """
    gamma = gamma_constants[radionuclido]
    return xdot_uSv_h * (d_m**2) / gamma


dist_objetos_m = 0.20  
dist_jeringa_m = 1.00  


mediciones = {
    "Objeto 1 (plumón, F-18)": {
        "radionuclido": "F-18",
        "distancia_m": dist_objetos_m,
        "xdot_uSv_h": {
            "Antes de limpiar": 20.0,
            "Después de limpiar": 3.0,
            "Algodón (frotis)": 4.0
        }
    },
    "Objeto 2 (nivelador, F-18)": {
        "radionuclido": "F-18",
        "distancia_m": dist_objetos_m,
        "xdot_uSv_h": {
            "Antes de limpiar": 7.0,
            "Después de limpiar": 1.0,
            "Algodón (frotis)": 2.0
        }
    },
    "Objeto 3 (cocodrilo con talco simulado)": {
        "radionuclido": None,  # sin fuente
        "distancia_m": dist_objetos_m,
        "xdot_uSv_h": {
            "Antes de limpiar": 0.5,
            "Después de limpiar": 0.2,
            "Algodón (frotis)": 1.0
        }
    },
    "Jeringa con F-18 líquido": {
        "radionuclido": "F-18",
        "distancia_m": dist_jeringa_m,
        "xdot_uSv_h": {
            "Medición a 100 cm": 2.0
        }
    }
}



for nombre, info in mediciones.items():
    radionuclido = info["radionuclido"]
    d_m = info["distancia_m"]

    print(f"\n {nombre} ")
    print(f"Distancia de medición: {d_m:.2f} m")

    for condicion, xdot in info["xdot_uSv_h"].items():
        print(f"- {condicion}: Ẋ = {xdot:.3f} µSv/h")

        if radionuclido is not None:
            A = actividad_MBq(xdot, d_m, radionuclido)
            print(f"  Actividad estimada: {A:.2f} MBq")
        else:
            print("  → Sin cálculo de actividad (objeto con talco simulado, sin radionúclido)")
