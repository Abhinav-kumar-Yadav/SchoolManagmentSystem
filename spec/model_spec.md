# This plan use to implement models for registering users
## Discription: 
- This project have and also in future can have multiple apps for purpose of scalibility and maintainbility.
- Each apps will created on basis of model, the models which will be depends upon each other will in same app and differnt app have model for which not depend on each other.

## `mainServer` 
-will app models and views logic which use to login register Students , Teachers , Managments for now(infuture it may extands).

## `studentServer`
- will handle the login of student and also handele the student uploads , fees submition , leave or other types of requests (for now keep this but infuture may increase).
Each student will get unique School_id this id will represent School level unique Id desipte Rollno which work per class.

## `teacherServer` 
- will handle leave request , salary seeing , attendance marking , teacher will see selective student marks and remarks by using studnet school_id.
- 

## `classManagment`
- It will manage class related Managments like Teacher class alotment , subject allotment.
- Studnet class arrengments .
- Teacher Salary dispatches related works .
- Studnet fees managment 

## `genralManagment`
- It will have model related to Bus Driver managment , Bus route Managment and their wages related models
- It also manage school workers and their wages dispatch.


## Coding sttyles 
This project is using sqllite3 db for storing database . 
Each model will have it's signature so taht it become eassy to recognise.
The coding style should be simple and biggner friendly.


## Sequrity
- Model code should not have things that can cause sql pentrations.
