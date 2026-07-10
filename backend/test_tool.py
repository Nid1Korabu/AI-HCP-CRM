from app.tools.log_interaction import log_interaction

result = log_interaction(
    """
Yesterday I met Dr. Rajesh
at Apollo Hospital.

We discussed CardioX.

He was very interested.

Follow up next Monday.
"""
)

print(result)