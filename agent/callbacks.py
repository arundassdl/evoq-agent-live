import requests
import os

def callback(job, connection, result, *args, **kwargs):
    from agent.server import Server

    #press_url = Server().press_url
    #requests.post(url=f"{press_url}/api/method/press.api.callbacks.callback", data={"job_id": job.id})

#    agent_directory = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#    press_url = Server(directory=agent_directory).press_url
#    requests.post(url=f"{press_url}/api/method/press.api.callbacks.callback", data={"job_id": job.id})
    press_url = Server().press_url
    press_token = Server().config.get("press_token")
    requests.post(
        url=f"{press_url}/api/method/press.api.callbacks.callback",
        data={"job_id": job.id, "token": press_token},
    )
