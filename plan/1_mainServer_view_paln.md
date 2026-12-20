# This is Plan to implement the model of `mainServer` for registering Students ,Teachers and others




## Discription
- This use for only `mainServer`
- This plan use to implement the view to register diffent user or components of School.
- first make User registration by using default User api given by Django.

## Architecture and role scope
- VIDYAVERSE is distributed school-management software, not a centralized SaaS platform: one software clone is used for each school.
- `genralManagment` users manage general school roles and responsibilities separately from `classManagment` users, who manage class-related responsibilities.
- Keep the General Management and Class Management roles and permissions distinct.

## Name of the view
~ def userRegister():~ also check for not using cross or pre used named. If it used pre named name alert the progrmmer.






## Implementations
- Implement User registraion in mainserver by using default User api given by Django 
- use its following arguments
    - username (should maidatiory)
    - email    (should maindatiory)
    - password (should maindatiory)
    - first_name (should maindatiory)
    - last_name
    - groups   (choose among["Student","Teacher","Principal","classManagment","genralManagment"])
        - The required role input maps to one existing Django Group; do not let public requests create Groups.
        - Use one Django Group per role and keep each user's direct `user_permissions` empty for now.
        - Student: access only their own records.
        - Teacher: access assigned classes and students.
        - Principal: school-wide oversight.
        - `classManagment`: manage classes, subjects, and teacher assignments.
        - `genralManagment`: manage non-class school operations and register users, fee ,salary dispacth.
        - These are intended access scopes. Add model permissions to the relevant Groups as models are defined; enforce record ownership and class scope in the relevant views.
        - Give each role only the model permissions it needs. Principal permissions should be defined by required actions, not set to all permissions by default.
        - `is_staff` controls Django admin-site access only. Grant it only when admin-site access is required; it is not a role.
    - user_permissions: keep empty for now; assign role permissions to Groups after the related models exist.
    - is_staff  (only when Django admin-site access is required; not a role)
    - is_active (by default True)
    - last_login (automatic)
    - date_joined (automatic)
- use django_restframework to make this logic in this view
- use ModelSerialization in serialization of User
- give proper statuse with response 
- handdle run-time error with execption




## Assumption and Implimentation 
- Assume a superuser creates a `genralManagment` user and assigns the `genralManagment` group. Grant `is_staff` only if that user needs Django admin-site access.
- Use Django session authentication: verify credentials with `authenticate()`, then use `login()` to establish the session.
- Protect user registration so only an authenticated `genralManagment` user can create users and assign an allowed existing role Group.
- Check login state with `request.user.is_authenticated`.
- Add a logout API that uses Django's built-in `logout()` method to end the session.
- Set the session lifetime deliberately in project settings.




## checklist to check for completion 
[] geralManagment user first should get authenticate
[] user can get registration with username,email,password and first_name.
[] user can get assign role douring registraion
