import asyncio
import uuid
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

load_dotenv()

APP_NAME = "calculadora_streamlit"
USER_ID = "usuario_1"


def crear_agente_matematico():
    return Agent(
        name="agente_matematico",
        model="gemini-2.5-flash",
        instruction="""
        Eres un agente matemático integrado en una app de Streamlit.

        Ayudas con:
        - operaciones matemáticas
        - derivadas
        - integrales
        - geometría
        - simplificación de expresiones
        - explicación paso a paso
        - código con Python, SymPy, Streamlit y Plotly

        Responde siempre en español.
        Explica de forma clara y sencilla.
        """
    )


def generar_session_id():
    return str(uuid.uuid4())


def crear_runner():
    agente = crear_agente_matematico()

    session_service = InMemorySessionService()

    runner = Runner(
        agent=agente,
        app_name=APP_NAME,
        session_service=session_service,
    )

    return runner, session_service


async def consultar_agente_async(runner, session_service, session_id, mensaje):
    try:
        await session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            session_id=session_id,
        )
    except Exception:
        pass

    contenido = types.Content(
        role="user",
        parts=[
            types.Part(text=mensaje)
        ]
    )

    respuesta_final = ""

    async for evento in runner.run_async(
        user_id=USER_ID,
        session_id=session_id,
        new_message=contenido,
    ):
        if evento.content and evento.content.parts:
            for parte in evento.content.parts:
                if parte.text:
                    respuesta_final += parte.text

    return respuesta_final


def consultar_agente(runner, session_service, session_id, mensaje):
    return asyncio.run(
        consultar_agente_async(
            runner,
            session_service,
            session_id,
            mensaje
        )
    )