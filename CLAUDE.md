# CLAUDE.md

`django-stachoutils` is a reusable Django app published on PyPI: a grab-bag of
helpers shared across several Django projects (generic admin-like list views,
forms with inline formsets, logging handlers, template tags, management commands).
It is a library — there is no deployable application here.

## Layout

- `django_stachoutils/` — the package
  - `__init__.py` — string/number/file helpers (`strip_accents`, `format_number`, `truncate_chars`, `files_are_equal`, `urldecode`…)
  - `views/generic.py` — `generic_list()`: admin-like change list outside the admin (columns, filters, search, ordering, pagination, grouped admin actions). Filter classes `Filter`/`FilterSimple`/`FilterAll`/`FilterNone`.
  - `forms/models.py` — `ModelForm` that declares inline formsets via an inner `class Forms: inlines = {...}` (exposed as `form.inlineformsets`), validated and saved with the parent.
  - `forms/nested.py` — `NestedModelForm`: embeds a related model's form through an inner `class Nested: form = ...; fk = ...`.
  - `forms/widgets.py`, `forms/fields.py` — text editor / char-counter widgets, droppable image widget (sorl-thumbnail or django_thumbor).
  - `options.py` — `LogEntry` helpers (`log_addition`, `log_change`, `logs_for_forms` recursing into formsets/inlines) and `paginate()`.
  - `log.py` — logging handlers: `AdminEmailHandler`, `BufferingAdminEmailHandler`, `MessagelHandler` (proxies to `django.contrib.messages`; the typo in the name is public API, keep it).
  - `templatetags/stachoutils_extras.py` — pagination tags, table header/row tags for `generic_list`, misc filters.
  - `sql.py` (aggregates), `shortcuts.py` (CSV/XML/zip responses), `middlewares.py`, `storage.py` (`OverwriteStorage`), `decorators.py`, `profiler.py`
  - `management/commands/` — `dumpdata_related`, `hotspot_report`, `sync_permissions`
  - `static/`, `templates/` — jQuery-era JS/CSS and templates; any new file type must be added to `package_data` in `setup.py`.
- `tests/` — Django test suite with its own runner, one Django app per tested area.
- `tests/projects/django_project/` — demo project (login `super:user`).

## Running tests

The runner adds `..` to `PYTHONPATH` and must be launched from `tests/`:

```sh
cd tests
make tests                                   # whole suite
PYTHONPATH=.. python runtests.py forms       # one app
PYTHONPATH=.. python runtests.py views.test_generic_view.SomeTest.test_x
make coverage                                # what CI runs (writes coverage.lcov)
```

`runtests.py` overrides settings from `tests/settings.py` and auto-installs every
subdirectory of `tests/` that has an `__init__.py` as an app. A new test area is
therefore a new package in `tests/` (with a `models.py` if it needs models).

Dependencies: `django`, `future`, `Pillow`, `sorl-thumbnail`, `django_thumbor`, `coverage`.
CI (`.github/workflows/runtests.yml`) tests Python 3.11 against Django 4.2 and 5.2;
changes must work on both. The `Vagrantfile` provides an equivalent environment.

## Conventions

- Code must pass `ruff check` and `ruff format --check` (config in `ruff.toml`, run from
  the repository root; CI enforces both). A `.claude/` PostToolUse hook formats and lints
  each edited `.py` file.
- Existing code is a mix of English and French (comments, docstrings, user
  messages such as "Veuillez sélectionner une action"). Match the surrounding file.
- A few Python 2 shims remain (`future.utils.with_metaclass`, `past.builtins.basestring`,
  `from builtins import str as text`), hence the `future` dependency; don't spread them to new code.
- Commit messages are short, imperative, often prefixed by the area (`Generic List: …`, `options._log_for_forms(): …`).
- Releases: version lives only in `setup.py`; bump it in a dedicated commit
  (`Bump to X.Y.Z`, pre-releases as `X.Y.ZaN`). Work goes through PRs to `master`.
