# blr-gba-data

Various datasets related to the Greater Bengaluru Authority (GBA) for Bengaluru, India.

Explore the dataset:
- [Ward Basic Demographics](https://flatgithub.com/Vonter/blr-gba-data?filename=data/wards.csv&stickyColumnName=Sl_No).
- [Ward Boundaries](https://github.com/Vonter/blr-gba-data/tree/main/data/wards.geojson)

## Data

* [wards.csv](data/wards.csv?raw=1): Ward Basic Demographics as CSV file.
* [wards.geojson](data/wards.geojson?raw=1): Ward Boundaries as GeoJSON file.

For more details, refer to the [DATA.md](DATA.md).

## Scripts

- [parse.py](parse.py): Parses the raw PDF files to generate the CSV datasets

## License

This blr-gba-data dataset is made available under the Open Database License: http://opendatacommons.org/licenses/odbl/1.0/. 
Some individual contents of the database are under copyright by the Greater Bengaluru Authority.

You are free:

* **To share**: To copy, distribute and use the database.
* **To create**: To produce works from the database.
* **To adapt**: To modify, transform and build upon the database.

As long as you:

* **Attribute**: You must attribute any public use of the database, or works produced from the database, in the manner specified in the ODbL. For any use or redistribution of the database, or works produced from it, you must make clear to others the license of the database and keep intact any notices on the original database.
* **Share-Alike**: If you publicly use any adapted version of this database, or works produced from an adapted database, you must also offer that adapted database under the ODbL.
* **Keep open**: If you redistribute the database, or an adapted version of it, then you may use technological measures that restrict the work (such as DRM) as long as you also redistribute a version without such measures.

## Generating

Ensure that `python` and the required dependencies in `requirements.txt` are installed.

```
# Parse the Excel files
python parse.py
```

## Credits

- [Greater Bengaluru Authority](https://bbmp.gov.in/gba-corporations-delimitation-2025/index.html)

## AI Declaration

Components of this repository, including code and documentation, were written with assistance from Claude AI.
