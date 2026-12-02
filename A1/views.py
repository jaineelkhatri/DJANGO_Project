from bson import ObjectId
from bson.errors import InvalidId
from django.http import Http404
from django.shortcuts import redirect, render
from pymongo.errors import PyMongoError
from .db import get_students_collection
from .forms import RegistrationForms


def _build_student_data(form):
    """Extract cleaned form data with human-readable choice labels."""
    data = dict(form.cleaned_data)
    data['department_display'] = dict(form.fields['department'].choices).get(
        data['department'], data['department']
    )
    data['semester_display'] = dict(form.fields['semester'].choices).get(
        data['semester'], data['semester']
    )
    return data


def _get_object_id(student_id):
    """Parse a string ID into a BSON ObjectId or raise Http404."""
    try:
        return ObjectId(student_id)
    except InvalidId as exc:
        raise Http404('Invalid student ID.') from exc


def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = RegistrationForms(request.POST)

        if form.is_valid():
            data = _build_student_data(form)
            try:
                get_students_collection().insert_one(data.copy())
            except PyMongoError as exc:
                form.add_error(None, f'Could not save registration to MongoDB: {exc}')
            else:
                return render(request, 'output.html', {'i': data})
    else:
        form = RegistrationForms()

    return render(request, 'register.html', {'form': form})


def student_list(request):
    students = []
    error = None
    try:
        cursor = get_students_collection().find().sort('_id', -1)
        for doc in cursor:
            doc['id'] = str(doc['_id'])
            students.append(doc)
    except PyMongoError as exc:
        error = f'Could not load students from MongoDB: {exc}'

    return render(request, 'student_list.html', {'students': students, 'error': error})


def student_create(request):
    if request.method == 'POST':
        form = RegistrationForms(request.POST)
        if form.is_valid():
            data = _build_student_data(form)
            try:
                get_students_collection().insert_one(data.copy())
            except PyMongoError as exc:
                form.add_error(None, f'Could not create student in MongoDB: {exc}')
            else:
                return redirect('student_list')
    else:
        form = RegistrationForms()

    return render(request, 'student_form.html', {'form': form, 'is_edit': False})


def student_update(request, student_id):
    oid = _get_object_id(student_id)
    collection = get_students_collection()

    try:
        student = collection.find_one({'_id': oid})
    except PyMongoError as exc:
        return render(
            request,
            'student_form.html',
            {'form': RegistrationForms(), 'is_edit': True, 'error': f'Could not load student: {exc}'},
        )

    if not student:
        raise Http404('Student not found.')

    if request.method == 'POST':
        form = RegistrationForms(request.POST)
        if form.is_valid():
            data = _build_student_data(form)
            try:
                collection.update_one({'_id': oid}, {'$set': data})
            except PyMongoError as exc:
                form.add_error(None, f'Could not update student in MongoDB: {exc}')
            else:
                return redirect('student_list')
    else:
        form = RegistrationForms(initial={
            'name': student.get('name', ''),
            'roll_number': student.get('roll_number', ''),
            'email': student.get('email', ''),
            'phone': student.get('phone', ''),
            'department': student.get('department', ''),
            'semester': student.get('semester', ''),
        })

    return render(request, 'student_form.html', {'form': form, 'is_edit': True, 'student_id': student_id})


def student_delete(request, student_id):
    if request.method == 'POST':
        oid = _get_object_id(student_id)
        try:
            get_students_collection().delete_one({'_id': oid})
        except PyMongoError:
            pass
    return redirect('student_list')



def student_list(request):
    students = []
    error = None
    try:
        cursor = get_students_collection().find().sort('_id', -1)
        for doc in cursor:
            doc['id'] = str(doc['_id'])
            students.append(doc)
    except PyMongoError as exc:
        error = f'Could not load students from MongoDB: {exc}'

    return render(request, 'student_list.html', {'students': students, 'error': error})


def student_create(request):
    if request.method == 'POST':
        form = RegistrationForms(request.POST)
        if form.is_valid():
            data = _build_student_data(form)
            try:
                get_students_collection().insert_one(data.copy())
            except PyMongoError as exc:
                form.add_error(None, f'Could not create student in MongoDB: {exc}')
            else:
                return redirect('student_list')
    else:
        form = RegistrationForms()

    return render(request, 'student_form.html', {'form': form, 'is_edit': False})


def student_update(request, student_id):
    oid = _get_object_id(student_id)
    collection = get_students_collection()

    try:
        student = collection.find_one({'_id': oid})
    except PyMongoError as exc:
        return render(
            request,
            'student_form.html',
            {'form': RegistrationForms(), 'is_edit': True, 'error': f'Could not load student: {exc}'},
        )

    if not student:
        raise Http404('Student not found.')

    if request.method == 'POST':
        form = RegistrationForms(request.POST)
        if form.is_valid():
            data = _build_student_data(form)
            try:
                collection.update_one({'_id': oid}, {'$set': data})
            except PyMongoError as exc:
                form.add_error(None, f'Could not update student in MongoDB: {exc}')
            else:
                return redirect('student_list')
    else:
        form = RegistrationForms(initial={
            'name': student.get('name', ''),
            'roll_number': student.get('roll_number', ''),
            'email': student.get('email', ''),
            'phone': student.get('phone', ''),
            'department': student.get('department', ''),
            'semester': student.get('semester', ''),
        })

    return render(request, 'student_form.html', {'form': form, 'is_edit': True, 'student_id': student_id})


def student_delete(request, student_id):
    if request.method == 'POST':
        oid = _get_object_id(student_id)
        try:
            get_students_collection().delete_one({'_id': oid})
        except PyMongoError:
            pass
    return redirect('student_list')