import { API_ROUTES } from "../constants/apiRoutesConstants";
import type { Rol, RolCreate, RolUpdate } from "../models/rol.model";
import { createCrudService } from "./crud.service";

export const rolService = createCrudService<Rol, RolCreate, RolUpdate>(
  API_ROUTES.ROLES,
);
