from typing import Optional
from pydantic import *  # noqa: F401,F403
import pytest
import clients.http.common_service as common_service
from clients.http.common_service.models import *  # noqa: F401


@pytest.mark.skip
async def test_v1_search_get(common_service_search_api: common_service.SearchApi) -> None:
    query: Optional[StrictStr] = None
    skip: Optional[StrictInt] = None
    number: Optional[StrictInt] = None
    size: Optional[StrictInt] = None
    x_dm_auth_token: Optional[StrictStr] = None
    x_dm_bb_render_mode: Optional[StrictStr] = None
    response = await common_service_search_api.v1_search_get(
        query=query,
        skip=skip,
        number=number,
        size=size,
        x_dm_auth_token=x_dm_auth_token,
        x_dm_bb_render_mode=x_dm_bb_render_mode,
    )
    assert response
