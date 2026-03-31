import datetime
from typing import List

from moco_wrapper.util.endpoint import Endpoint


class MWRAPBase(object):
    """
    Base class all other model classes inherit
    """

    def _convert_date_to_iso(self, date_to_convert: datetime.date):
        """
        Converts a datetime object to iso format need by the api

        :param date_to_convert: datetime.date object to convert

        :type date_to_convert: datetime.date

        :returns: Date in iso format (YYYY-MM-DD)
        :rtype: str
        """
        return datetime.date(
            date_to_convert.year,
            date_to_convert.month,
            date_to_convert.day
        ).isoformat()


    def _handle_global_filters(self, ids: List[int | str], updated_after: datetime.datetime | str) -> dict:
        """
        Handles global filters for models

        :param ids: List of IDs to filter
        :param updated_after: Only items updated after this date

        :type ids: list
        :type updated_after: datetime.datetime, str

        :returns: Dictionary of parameters to add to request
        :rtype: dict
        """
        params = {}

        if ids is not None:
            params["ids"] = ",".join([str(i) for i in ids])

        if updated_after is None:
            return params

        if isinstance(updated_after, datetime.date):
            if not isinstance(updated_after, datetime.datetime):
                updated_after = datetime.combine(updated_after, datetime.time.min)

            params["updated_after"] = updated_after.astimezone().isoformat(timespec="seconds")
        else:
            params["updated_after"] = updated_after

        return params


    @staticmethod
    def endpoints() -> List[Endpoint]:
        """
        Returns all models associated with the model

        :returns: List of endpoint objects
        :rtype: list
        """
        return []
