# This is Plan to implement the model of `mainServer` for registering Students ,Teachers and others

## Discription
- This use for only `mainServer`
- This plan use to implement the model to register diffent user or components of School.
- first make User registration by using default User api given by Django.


## Implementations
- Implement User registraion in mainserver by using default User api given by Django 
- use its following arguments
    - username (should maidatiory)
    - email    (should maindatiory)
    - password (should maindatiory)
    - first_name (should maindatiory)
    - last_name
    - groups   (choose among["Student","Teacher","Principle","classManagment","genralManagment"])
    - user_permissions 
    - is_staff  (for Managment and Principle)
    - is_active (by default True)
    - last_login (automatic)
    - date_joined (automatic)




## checklist to check for completion 
[] user can get registration with username,email,password and first_name.
[] user can get assign role douring registraion
