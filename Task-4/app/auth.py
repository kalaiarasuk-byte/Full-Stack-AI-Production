from fastapi import BackgroundTasks


def send_welcome_email(email: str):
    print(f"Welcome email sent to {email}")


class router:
    ...

@router.post("/register")
def register(
    email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(
        send_welcome_email,
        email
    )

    return {
        "message": "Registration successful"
    }