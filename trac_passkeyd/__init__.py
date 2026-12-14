from pathlib import Path

from trac.core import Component, implements
from trac.web.api import IRequestFilter
from trac.web.chrome import ITemplateProvider, add_script


class PasskeyPlugin(Component):

    implements(IRequestFilter, ITemplateProvider)

    # IRequestFilter

    def pre_process_request(self, req, handler):
        if not req.is_authenticated:
            add_script(req, 'passkeyd/login.js')
        return handler

    def post_process_request(self, req, template, data, metadata):
        return template, data, metadata

    # ITemplateProvider

    def get_htdocs_dirs(self):
        return [
            ('passkeyd', str(Path(__file__).parent / 'htdocs'))
        ]

    def get_templates_dirs(self):
        return []
