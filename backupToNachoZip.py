#! python3
# backupToNachoZip.py - copies entire folder and contents into a ZIP file whose filename increments.

import zipfile,os

def backupToZip(folder):
    # Backing up entire contents of 'folder' into a ZIP file.

    folder = os.path.abspath(folder) # make sure folder is absolute.

    # Figure out thr filename this code should use based on what files already exist.

    number = 1
    while True:
        zipFilename = os.path.basename(folder) + '_chip' + str(number) + '.zip'
        if not os.path.exists(zipFilename):
            break
        number = number + 1

    # TODO: Create the ZIP file.
    print(f'Creating {zipFilename} . . .')
    backupZip = zipfile.ZipFile(zipFilename, 'w')
    

    # TODO: Walk the entire folder tree and compress the files in each folder.
    print('Done, added all chips to the Nacho Bowl')

backupToZip('C:\\groundbeefnachosupreme')

