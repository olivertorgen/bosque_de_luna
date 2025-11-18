# main.py
from engine.core import Engine

def main():
    engine = Engine()
    engine.run()

if __name__ == "__main__":
    main()

{
  "inicio": {
    "title": "Claro Dormido",
    "desc": "Luna despierta sobre un colchón de flores. El bosque respira suave.",
    "choices": [
      {"text": "Tocar la flor", "effect": {"harmony": 10}},
      {"text": "Patear la rama", "effect": {"chaos": 5}},
      {"text": "Escuchar a los pájaros", "effect": {"harmony": 5, "event_chance": 30}}
    ]
  },
  "sendero": {
    "title": "Sendero Bifurcado",
    "desc": "Dos caminos se abren: Menta (seguro) y Ciruela (misterioso).",
    "choices": [
      {"text": "Camino Menta", "logic": "if harmony>50 chance criatura"},
      {"text": "Camino Ciruela", "logic": "si chaos>40 mayor prob. de evento caos"},
      {"text": "Volver al Claro", "logic": "vuelve"}
    ]
  },
  "rio": {
    "title": "Río Susurrante",
    "desc": "Un puente a medias y el agua que canta. ¿Arreglas o pasás?",
    "choices": [
      {"text": "Reparar el puente", "effect": {"harmony": 15}},
      {"text": "Saltar por encima", "effect": {"success_base": 80, "fail_chaos": 10}},
      {"text": "Ignorar", "effect": {"chaos": 10}}
    ]
  },
  "finales": {
    "armonioso": {"cond": "harmony>=70 && chaos<=40", "desc": "El Árbol del Corazón florece. El bosque celebra."},
    "neutro": {"cond": "harmony>=40 && chaos<=60", "desc": "El bosque cambia, la vida sigue con nuevas formas."},
    "caotico": {"cond": "chaos>60", "desc": "El bosque entra en reinicio. Luna despierta otra vez."}
  }
}