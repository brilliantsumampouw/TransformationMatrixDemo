import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Define the original shape: a square
original_points = np.array([
    [0, 0],
    [1, 0],
    [1, 1],
    [0, 1],
    [0, 0]  # Close the square
])

def apply_transformation(points, transformation_matrix):
    # Convert points to homogeneous coordinates
    homogeneous_points = np.column_stack((points, np.ones(len(points))))
    # Apply transformation
    transformed_homogeneous = homogeneous_points @ transformation_matrix.T
    # Convert back to 2D
    transformed_points = transformed_homogeneous[:, :2]
    return transformed_points

def plot_shapes(original, transformed):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.plot(original[:, 0], original[:, 1], 'b-', label='Original', linewidth=2)
    ax.plot(transformed[:, 0], transformed[:, 1], 'r-', label='Transformed', linewidth=2)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.legend()
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title('2D Matrix Transformations')
    return fig

# Initialize session state for page navigation
if 'page' not in st.session_state:
    st.session_state.page = 'welcome'

if st.session_state.page == 'welcome':
    st.title("Matrix Transformation Demo")
    st.write("This interactive app allows you to explore 2D matrix transformations on a geometric shape (a square).")
    st.write("Use the sidebar to select and apply transformations like translation, scaling, rotation, shearing, and reflection.")
    st.write("Click Below To Start")
    
    if st.button("Start Demo"):
        st.session_state.page = 'demo'
        st.rerun()

elif st.session_state.page == 'demo':
    st.title("2D Matrix Transformations Demo")

    st.sidebar.header("Select Transformation")

    transformation = st.sidebar.selectbox(
        "Choose a transformation:",
        ["None", "Translation", "Scaling", "Rotation", "Shearing", "Reflection"]
    )

    transformed_points = original_points.copy()

    if transformation == "Translation":
        tx = st.sidebar.number_input("X Shift", value=0.0, step=0.1)
        ty = st.sidebar.number_input("Y Shift", value=0.0, step=0.1)
        T = np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]])
        transformed_points = apply_transformation(original_points, T)

    elif transformation == "Scaling":
        sx = st.sidebar.number_input("X Scale Factor", value=1.0, step=0.1, min_value=0.1)
        sy = st.sidebar.number_input("Y Scale Factor", value=1.0, step=0.1, min_value=0.1)
        S = np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]])
        transformed_points = apply_transformation(original_points, S)

    elif transformation == "Rotation":
        angle_deg = st.sidebar.number_input("Angle (degrees)", value=0.0, step=1.0)
        angle_rad = np.radians(angle_deg)
        R = np.array([[np.cos(angle_rad), -np.sin(angle_rad), 0],
                      [np.sin(angle_rad), np.cos(angle_rad), 0],
                      [0, 0, 1]])
        transformed_points = apply_transformation(original_points, R)

    elif transformation == "Shearing":
        shx = st.sidebar.number_input("X Shear Factor", value=0.0, step=0.1)
        shy = st.sidebar.number_input("Y Shear Factor", value=0.0, step=0.1)
        Sh = np.array([[1, shx, 0], [shy, 1, 0], [0, 0, 1]])
        transformed_points = apply_transformation(original_points, Sh)

    elif transformation == "Reflection":
        axis = st.sidebar.selectbox("Choose axis:", ["X-axis", "Y-axis", "Line y=x"])
        if axis == "X-axis":
            Ref = np.array([[1, 0, 0], [0, -1, 0], [0, 0, 1]])
        elif axis == "Y-axis":
            Ref = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1]])
        elif axis == "Line y=x":
            Ref = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
        transformed_points = apply_transformation(original_points, Ref)

    # Plot the shapes
    fig = plot_shapes(original_points, transformed_points)
    st.pyplot(fig)
