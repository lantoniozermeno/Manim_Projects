from manim import *

# manim -pql 3dscene.py PyramidScene
# SHIFT UNTO SCREEN
equation = 0
t = 0

class IntroText(Scene):
    def construct(self):
        initial_text = Text("How does an .obj file work?").to_edge(UP, buff=1)
        
        self.play(Write(initial_text))
        
        self.wait(1)
        
        transformed_text = Text("First, what's inside an .obj file?").to_edge(UP, buff=1)
        self.play(Transform(initial_text, transformed_text))
        
        self.wait(1)
        
        # Paso 3: Hacer que el texto desaparezca
        self.play(Uncreate(initial_text))

class PyramidScene(ThreeDScene):
    def construct(self):
        # Vertices of the pyramid
        vertices = [
            [0.0, 0.0, 2.0],    # v1
            [1.0, 1.0, 0.0],  # v2
            [1.0, -1.0, 0.0],   # v3
            [-1.0, 1.0, 0.0], # v4
            [-1.0, -1.0, 0.0]   # v5
        ]

        # Faces of the pyramid (OBJ indices are 1-based, so we subtract 1)
        faces = [
            [2, 0, 4],
            [4, 0, 3],
            [3, 1, 2, 4],
            [1, 0, 2],
            [3, 0, 1]
        ]

        # Create the pyramid using Polygon for each face
        pyramid = VGroup(*[
            Polygon(*[vertices[i] for i in face], stroke_color=WHITE, fill_color=BLUE, fill_opacity=0.5)
            for face in faces
        ])

        # Create Polygon objects for all faces
        polygons = VGroup(*[
            ThreeDVMobject().set_points_as_corners([*[vertices[i] for i in face], vertices[face[0]]])
            .set_fill(color=YELLOW, opacity=0.5).set_stroke(width=0.5)
            for face in faces
        ])

        # Create ThreeDAxes
        axes = ThreeDAxes()

        # Create Points
        dots = VGroup(*[Dot3D(point=vertex, color=GOLD) for vertex in vertices])

        # Add axes and pyramid to the scene
        self.add(axes, pyramid)

        # Rotate the camera to view the pyramid
        self.move_camera(phi=75 * DEGREES, theta=30 * DEGREES, run_time=2)
        self.begin_ambient_camera_rotation(rate=0.05)

        # Creating separate Text objects for each vertex
        vertex_texts = VGroup(*[
            Text(f"v{i+1} {v[0]}, {v[1]}, {v[2]}", font_size=24)
            for i, v in enumerate(vertices)
        ])

        # Creating separate Text objects for each face
        face_texts = VGroup(*[
            Text(f"f {f[0]+1}, {f[1]+1}, {f[2]+1}", font_size=24)
            for f in faces
        ])

        # Position the vertex texts in the top right corner
        vertex_texts.arrange(DOWN, aligned_edge=LEFT).to_edge(UR, buff=1)

        # Add the texts as fixed-in-frame objects
        for text in vertex_texts:
            self.add_fixed_in_frame_mobjects(text)

        vertex_labels = VGroup()
        for i, dot in enumerate(dots):
            label = Text(f"{i+1}", font_size=24).next_to(dot, OUT, buff=0.1)
            vertex_labels.add(label)

        # Adding labels to the scene
        

        # Play the animations for dots, vertex texts, and labels simultaneously
        animations = []
        animations.append(FadeOut(pyramid))
        for dot, text, label in zip(dots, vertex_texts, vertex_labels):
            animations.append(FadeIn(dot))
            animations.append(Write(text))
            animations.append(FadeIn(label))  # Add the label to the animations

        self.play(LaggedStart(*animations, lag_ratio=0.4), run_time=3)
        animations.clear()
        

        for dot, text in zip(dots, vertex_texts):
            # Highlight the entire text object
            self.play(
                Indicate(dot, color=YELLOW),
                Indicate(text, color=YELLOW),  # Apply Indicate to the whole text object
                run_time=1
            )


        # Creating separate Text objects for each face
        face_texts = VGroup(*[
            Text(f"f {f[0]+1}, {f[1]+1}, {f[2]+1}", font_size=24)
            for f in faces
        ])

        # Position the face texts below the vertex texts
        face_texts.arrange(DOWN, aligned_edge=LEFT).next_to(vertex_texts, DOWN, buff=0.5)

        # Add the face texts as fixed-in-frame objects
        for text in face_texts:
            self.add_fixed_in_frame_mobjects(text)

        # Animate each face and its corresponding text
        animations = []
        for poly, text in zip(polygons, face_texts):
            animations.append(FadeIn(poly))
            animations.append(Write(text))
        animations.append(FadeOut(dots))

        self.play(LaggedStart(*animations, lag_ratio=0.3), run_time=3)
        animations.clear()

        first_face = faces[4]  # Assuming this is the first face
        first_polygon = polygons[4]
        first_face_text = face_texts[4]

        # Change the color of the text of the selected face to pink
        self.play(
            first_polygon.animate.set_color(PINK),
            first_face_text.animate.set_color(PINK),
            run_time=1
        )
        
        # Highlight the entire text of each vertex in the first face
        for index in first_face:
            vertex = dots[index]
            vertex_text = vertex_texts[index]
            self.play(
                Indicate(vertex, color=YELLOW, scale_factor=1.5),
                FadeOut(vertex),
                Indicate(vertex_text, color=YELLOW),
                run_time=1
            )

        grid = NumberPlane(
            x_range=[-2.5, 2.2, 0.6],  # Customize these ranges and step sizes as needed
            y_range=[-2.5, 2.2, 0.6],
            background_line_style={
                "stroke_color": PINK,
                "stroke_width": 4,
                "stroke_opacity": 0.5
            }
        )
        #grid.rotate(PI / 2, axis=RIGHT)  # Rotate the grid to align with the Z plane
        grid.move_to(ORIGIN)

        self.play(Unwrite(vertex_texts), Unwrite(face_texts), first_polygon.animate.set_color(YELLOW))
        self.move_camera(phi=80 * DEGREES, theta=160 * DEGREES,zoom=1.2, frame_center=pyramid)

        # Add the grid to the scene
        self.add(grid)
        self.play(
            Create(grid, run_time=3, lag_ratio=0.1),
        )

        # Animate the grid moving up and down along the Z axis
        self.play(grid.animate.shift(OUT * 1.5), run_time=1.5)
        self.play(grid.animate.shift(IN * 1.5), run_time=1.5)
        

        # Focus on a specific edge (for example, the edge between v1 and v2)



        # Additional camera rotation or scene manipulation
        # self.begin_ambient_camera_rotation(rate=0.1)
        # self.wait(4)




        # Focus on a specific edge (for example, the edge between v1 and v2)
        edge_start = vertices[0]  # v1
        edge_end = vertices[1]  # v2
        # Create Dot3D objects for edge vertices
        edge_start_dot = Dot3D(point=edge_start, color=RED, radius=0.1)
        edge_end_dot = Dot3D(point=edge_end, color=RED, radius=0.1)
        base_dot = Dot3D(point=(0,0,0), color=GREEN, radius=0.1)

        edge_start_dot_z = Dot3D(point=edge_start, color=GREEN, radius=0.1)

        def update_opacity(mob, alpha):
            initial_opacity = 0.5
            final_opacity = 0.2

            # Calcula la nueva opacidad basada en alpha.
            new_opacity = (1 - alpha) * initial_opacity + alpha * final_opacity

            for submob in mob.submobjects:
                submob.set_opacity(new_opacity)
        
        self.move_camera(phi=80 * DEGREES, theta=330 * DEGREES)

        # Add edge dots to the scene
        self.add(edge_start_dot, edge_end_dot)
        edge = Line3D(start=edge_start, end=edge_end, color=RED)
        self.add(edge)

        # Anima el cambio de opacidad.
        self.play(UpdateFromAlphaFunc(polygons, update_opacity), Create(edge), Create(edge_start_dot), Create(edge_end_dot), run_time=2)


        self.wait(1)

        def z_component_line(point_coords):
            return Line3D(start=point_coords, end=[point_coords[0], point_coords[1], 0], color=GREEN, thickness=0.03)

        # Create and add the Z component lines for p1 and p2
        z_line_p1 = z_component_line(edge_start)
        
        # Create a new edge with the desired color

        self.play(GrowFromPoint(z_line_p1, edge_start), FadeIn(edge_start_dot_z, run_time=0.5))
        self.play(FadeIn(base_dot, run_time=0.5))

        z_axis_line = Prism(dimensions=[3, 0.01, 0.05], fill_color=RED).move_to([0, 0, -0.3])

        # Prepare animations for fading out objects
        fade_out_anims = [
            FadeOut(edge_start_dot, run_time=0.6),
            FadeOut(edge_end_dot, run_time=0.6),
            FadeOut(edge, run_time=0.6),
            FadeOut(grid),
            FadeOut(axes),
            GrowFromCenter(z_axis_line)
        ]
        
        
        new_center = z_line_p1.get_center() + LEFT*2 + OUT*0.5
        # Move the camera and play the fade-out animations simultaneously
        self.move_camera(
            phi=90 * DEGREES, 
            theta=90 * DEGREES,
            zoom=1.8,
            added_anims=fade_out_anims,
            focal_distance=500,
            frame_center=new_center
        )


        # Create a Text object for "plane z"
        plane_z_text = Text("Z component of the vertex", font_size=18).to_edge(UL, buff=0.2).shift(RIGHT+DOWN*1.5)
        func_if_eq = MathTex("(p1_z - slicing plane_z) * (p2_z - slicing plane_z) < 0").to_edge(UR, buff=0.5)
        operacion = MathTex("(", 0.0, ") * (", 0.0, ") < 0")
        func_text = MathTex("result = ", 0.0)
        func_text.to_corner(UR)  # Move the function display to the upper left corner
        self.add(plane_z_text, func_if_eq)

        

        # Define an updater for the function text
        def update_func_text(func_text):
            global equation
            z_val = z_axis_line.get_z()
            equation = (2 - z_val) * (0 - z_val)
            nueva_func_text = MathTex("result = ", "{:.1f}".format(equation))
            func_text.become(nueva_func_text).next_to(operacion, DOWN)
            self.add_fixed_in_frame_mobjects(func_text)
        
        def update_operacion(operacion):
            global equation
            z_val = z_axis_line.get_z()
            p1_eq = 2 - z_val
            p2_eq = 0 - z_val
            nueva_operacion = MathTex(f"({p1_eq:.1f}) * ({p2_eq:.1f}) < 0")
            operacion.become(nueva_operacion).next_to(func_if_eq, DOWN)
            self.add_fixed_in_frame_mobjects(operacion)
            if equation >= 0:
                operacion.set_color(RED)
            else:
                operacion.set_color(GREEN)
        

        # Add the text to the scene
        self.add_fixed_in_frame_mobjects(plane_z_text, func_if_eq)
        self.add(z_axis_line)
        self.play(Create(plane_z_text), Create(func_if_eq), Create(func_text))
        self.add_fixed_in_frame_mobjects(operacion, func_text)
        # Add the updater to the function text
        operacion.add_updater(update_operacion)
        func_text.add_updater(update_func_text)

        # Animate the dot moving along the z-axis
        self.play(z_axis_line.animate.shift([0, 0, 2.6]), run_time=4)
        self.play(z_axis_line.animate.shift([0, 0, -1.2]), run_time=2.5)
        operacion.set_color(GREEN)

        z_axis_line_transformed = Prism(dimensions=[3, 3, 0.05], fill_color=RED, fill_opacity=0.3).move_to([0, 0, 1.2])
        self.wait(1)
        new_axes = ThreeDAxes(x_length=5, y_length=5, z_length=5)
        anims = [
            FadeIn(axes, edge_start_dot, edge_end_dot, edge),
            FadeOut(base_dot, edge_start_dot_z, z_line_p1),
            Transform(z_axis_line, z_axis_line_transformed),
            Transform(axes, new_axes)
        ]

        new_center = edge.get_center() + LEFT*4 + OUT*1.4
        # Move the camera and play the fade-out animations simultaneously
        self.move_camera(
            phi=80 * DEGREES, 
            theta=135 * DEGREES,
            run_time=2,
            zoom=1.7,
            added_anims=anims,
            frame_center=new_center
        )
        self.stop_ambient_camera_rotation()
        self.begin_ambient_camera_rotation(rate=0.008)
        anims.clear()
        func_text.suspend_updating()
        self.play(Uncreate(func_text))
        vector = Arrow3D(np.array([0, 0, 0]), np.array([0, 0, 1.2]), color=GREEN, stroke_width=2)
        eq_punto_cq = MathTex("P=P_1+t(P_2-P_1)").next_to(operacion, DOWN*2.5).shift(RIGHT*1.5)
        eq_punto_cq_z = MathTex("P_z=P_1z+t(P_2z-P_1z)").next_to(operacion, DOWN*2.5).shift(RIGHT*1.5)
        self.add_fixed_in_frame_mobjects(eq_punto_cq)
        self.play(GrowFromPoint(vector, [0, 0, 0]), Create(eq_punto_cq))
        self.wait(2)
        self.add_fixed_in_frame_mobjects(eq_punto_cq_z)
        self.play(Create(eq_punto_cq_z), FadeOut(eq_punto_cq))
        eq_t = MathTex(r"t=\frac{P_{z} -P_{1} z}{P_{2} z-P_{1} z}").next_to(eq_punto_cq_z, DOWN)
        self.add_fixed_in_frame_mobjects(eq_t)
        self.play(Create(eq_t))

        self.wait(3)

        base_dot = Dot3D(point=(1,1,0), color=GOLD, radius=0.1)
        value_tracker = ValueTracker(t)
        
        # Ecuación inicial.
        eq_final = MathTex(r"P_{\text{intersection}}=P_1+", f"{t}", r"(P_2-P_1)").shift(RIGHT*2+DOWN)
        self.add_fixed_in_frame_mobjects(eq_final)
        self.play(Create(eq_final), FadeIn(base_dot))
        
  
        def update_eq_final(mob):
            new_t = value_tracker.get_value()
            new_mob = MathTex(r"P_{\text{intersection}}=P_1+", f"{new_t:.2f}", r"(P_2-P_1)").shift(RIGHT*2+DOWN)
            mob.become(new_mob)
            self.add_fixed_in_frame_mobjects(mob)
            mob.next_to(eq_final, DOWN * 1.5, aligned_edge=LEFT)

        # Función para actualizar la posición de P basada en t
        def update_dot_P(base_dot):
            # Calcular la nueva posición de P
            new_t = value_tracker.get_value()
            new_point = np.array([1,1,0]) + new_t * (np.array([0,0,2]) - np.array([1,1,0]))
            base_dot.move_to(new_point)

        # Animar el punto P moviéndose desde P1 a P2

        eq_final.add_updater(update_eq_final)
        base_dot.add_updater(update_dot_P)
        
        # Añadir a la escena.
        self.add(eq_final)

        # Animar el cambio en 't'.
        self.play(value_tracker.animate.set_value(0.6), run_time=3, rate_func=smooth)
        self.wait(1)

        # No olvides remover el updater cuando ya no sea necesario para evitar actualizaciones innecesarias.
        eq_t.remove_updater(update_eq_final)
        base_dot.remove_updater(update_dot_P)
        self.wait(5)