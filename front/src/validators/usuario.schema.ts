import * as Yup from "yup";

export const usuarioSchema = Yup.object({
  nombre: Yup.string()
    .required("El nombre es obligatorio")
    .max(100, "Máximo 100 caracteres"),
  apelido: Yup.string()
    .required("El apellido es obligatorio")
    .max(100, "Máximo 100 caracteres"),
  correo: Yup.string()
    .email("Correo no válido")
    .required("El correo es obligatorio"),
  id_rol: Yup.number()
    .typeError("Selecciona un rol")
    .required("El rol es obligatorio"),
  contrasena: Yup.string().when("isEdit", {
    is: false,
    then: (s) =>
      s.min(8, "Mínimo 8 caracteres").required("La contraseña es obligatoria"),
    otherwise: (s) => s.notRequired(),
  }),
});

export type UsuarioFormValues = Yup.InferType<typeof usuarioSchema>;
