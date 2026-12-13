import newton
import warp as wp

print("Newton:", newton.__version__)


# Build model
builder = newton.ModelBuilder()

builder.add_mjcf("arm26.xml")

model = builder.finalize()

# Initialize
state = model.state()

newton.eval_fk(
    model,
    model.joint_q,
    model.joint_qd,
    state
)

print("Bodies:", model.body_count)
print("Joints:", model.joint_count)

print("Tendon-related attributes:")

for name in dir(model):
    if "tendon" in name.lower():
        print(name)

viewer = newton.viewer.ViewerViser(
    port=8080
)

viewer.set_model(model)

viewer.begin_frame(0.0)
viewer.log_state(state)
viewer.end_frame()

try:
    while True:
        import time
        time.sleep(1)

except KeyboardInterrupt:
    print("Viewer stopped.")